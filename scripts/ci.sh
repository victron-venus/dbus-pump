#!/usr/bin/env bash
# Install once with --install, then run the same lint/type/test commands used by CI.
# The install mirrors .github/workflows/ci.yml: python-ci.yml with use-uv-lock,
# extras "dev", dependency group "build" and Python 3.12.13, resolved from uv.lock.
set -euo pipefail
cd "$(dirname "$0")/.."
python_bin="${CI_PYTHON:-$PWD/.venv-ci/bin/python}"
python_version="3.12.13"
if [[ "${1:-}" == --install ]]; then
  # The locked extras and group python-ci.yml installs. The checkout itself is not
  # built or installed: `python -m pytest` already puts the repository root on
  # sys.path, and a build hook must never run from this environment.
  UV_PROJECT_ENVIRONMENT=.venv-ci uv sync --locked --no-build --no-install-project --extra dev --group build --python "$python_version"
  # Tools the workflow installs in its own jobs: Bandit for release-security.yml and
  # twine for the local candidate packaging flow documented in docs/release-packaging.md.
  uv pip install --python "$python_bin" --require-hashes --only-binary=:all: -r .github/requirements-bandit-1.9.2.txt
  uv pip install --python "$python_bin" twine==6.1.0
  exit 0
fi
if [[ ! -x "$python_bin" ]]; then
  echo 'Run bash scripts/ci.sh --install first, or set CI_PYTHON to a prepared interpreter.' >&2
  exit 1
fi
if [[ "${1:-}" == security ]]; then
  "$python_bin" -m bandit -r . -lll -x ./.git/,./.venv/,./.venv-ci/,./tests/,./release-dist/,./dist/,./build/
  command -v trivy >/dev/null || { echo 'Install Trivy to run the same release dependency/secret scan locally.' >&2; exit 1; }
  trivy fs --scanners vuln,secret,misconfig --severity HIGH,CRITICAL --exit-code 1 --skip-dirs .git,.venv,.venv-ci,release-dist,dist,build .
  exit 0
fi
"$python_bin" -m ruff check .
"$python_bin" -m ruff format --check .
"$python_bin" -m pytest tests/ .github/release-tests/ .github/workflow-tests/ --cov=scripts --cov=. --cov-report=xml --cov-report=term-missing --cov-fail-under=80
