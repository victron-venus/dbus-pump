# Changelog

## [0.1.14] - Unreleased

### Changed

- ci: render the toolkit pin at e8b0536b (#244)

### Upgrade

TODO(release-owner)

### Security

TODO(release-owner)

## [0.1.13] - 2026-12-20

### Changed

- state how the documentation index is maintained (#172).
- keep local instruction files out of git.
- add a navigation index for docs/.
- verify the current default branch before reviewed merges.
- preserve automerge withdrawal after base advances (#155).
- reevaluate reviewed dependency merges after CI (#154).
- cover ordinary documentation without weakening validation (#152).
- scope builds while preserving documentation and security checks (#151).
- enable native compiled dependency updates (#150).
- remove obsolete review dependency (#149).

### Upgrade

This maintenance release changes build and release tooling. Pump control logic and runtime dependencies remain unchanged; a release build does not itself qualify a physical pump installation. Preserve an accepted package for rollback.

### Security

The setuptools build dependency is now 84.1.0. No new runtime security mechanism is claimed. Keep device control endpoints restricted and retain existing local safety interlocks.

All notable changes to this project will be documented in this file.

## [0.1.12] - 2026-11-02
### Changed

- Update the locked setuptools build tool from 84.0.0 to 84.1.0.
- Refresh grouped shared CI references while retaining aligned RC evidence pins.
- Use verified release IDs for asset uploads and bounded metadata propagation waits.

### Upgrade

This maintenance release changes build and release tooling. Pump control logic and runtime dependencies remain unchanged; a release build does not itself qualify a physical pump installation. Preserve an accepted package for rollback.

### Security

The setuptools build dependency is now 84.1.0. No new runtime security mechanism is claimed. Keep device control endpoints restricted and retain existing local safety interlocks.

## [0.1.11] - 2026-10-22

### Fixed

- Update certifi to 2026.10.19 to remove the distrusted emSign ECC Root CA - G3 (GHSA-6q48-6c7w-9gw2).

### Changed

- Allow the release API status to catch up for up to five minutes while preserving exact run identity, attempt and required-check validation.

### Upgrade

Use the documented update procedure and preserve local configuration. No configuration migration is required. Keep the previous immutable package available for rollback, and update affected server certificate chains instead of disabling TLS verification.

### Security

The locked certificate bundle incorporates the upstream trust-store correction. Certificate and hostname verification remain enabled. Offline package checks do not establish live device acceptance.

## [0.1.10] - 2026-10-18

### Changed

- Route Dependabot metadata approval through the trusted default branch while preserving the existing author and review policy.
- Refresh pinned shared CI workflows and their source-bound release validation.

### Upgrade

Use the documented upgrade procedure and preserve local configuration and data. No configuration migration is required. Keep the previous immutable release available for rollback.

### Security

This maintenance release preserves the existing security and release-validation requirements. Publication does not deploy the service or establish physical-device acceptance.

## [0.1.9] - 2026-10-17

### Changed

- Link the maintained source-bound RC fuzzing process and verified results.

### Upgrade

Use the existing installation procedure and preserve local configuration. This documentation maintenance release leaves runtime behavior and configuration unchanged.

### Security

No new runtime vulnerability fix or target-device acceptance is claimed. Existing release, integration and device validation remain required.

## [0.1.8] - 2026-10-15

### Fixed

- Interpret tank measurements using the explicit `HA_WATER_LEVEL_UNIT` (`%`
  or `cm`). Centimetre sources use the configured vertical-cylinder geometry;
  level, remaining volume and automatic valve decisions share one normalized
  measurement. Conflicting HA unit metadata and invalid samples are rejected.
- Validate geometry, control settings and timing before registering D-Bus
  services, and prevent rejected future samples from becoming valid later.
- Apply the configured circuit-breaker thresholds and update the example pump
  entity to `switch.pump_power_enable`.
- Make `--dry-run` read-only even on a GX with automatic control configured:
  use in-memory services, suppress actuator and heartbeat writes, and close the
  HTTP session on success or failure.
- Reject non-integer and unsupported manual `/Mode` values before they can
  trigger a switch command; do not truncate fractions into valid commands.

### Added

- English, Russian, German and Dutch display labels and D-Bus status text through
  `LANGUAGE`; service identities, paths and numeric values remain unchanged.
- Translated READMEs, operator and wiki guides, and reproducible SVG diagrams
  for architecture, calibration and valve hysteresis.
- Color measurement-process and before/after charts, a reproducible calculation
  walkthrough, and dated read-only Cerbo telemetry evidence, with result summaries
  in all four READMEs and a dedicated wiki page.

### Changed

- Require positive fuzz engine execution counts, instrumented production code and validated seed corpora before accepting RC evidence.
- Add regression tests for malformed reports, unsafe corpora and incomplete seed replay; retain the existing coverage requirements.
- Keep mutation campaigns restricted to public RCs and use deterministic seed checks in ordinary CI.
- Cover centimeter/percentage normalization, invalid tank geometry and unit mismatches in the same bounded control fuzz target, with production instrumentation and synthetic boundary seeds.

### Upgrade

- Set `HA_WATER_LEVEL_UNIT = "cm"` when the primary HA entity reports
  centimetres, and configure capacity, empty-reading offset and cylinder radius.
  The default `%` remains appropriate for an actual percentage source.
- `TANK_WATER_CM_ENTITY` is now diagnostic only. Remaining volume follows the
  primary measurement instead of an independent secondary sensor; review this
  change before upgrading installations that previously used different sources.
- Preserve the existing control owner. Sites controlled by HA automations should
  keep `ENABLE_CONTROL = False`. A normal service shutdown still attempts to
  close the city-water valve, including in monitoring mode.
- Keep the previous accepted package and configuration available for rollback. The exact candidate still requires applicable device and integration acceptance.

### Security

Dry-run previews and malformed manual `/Mode` values are prevented from issuing actuator requests. RC publication rejects absent or invalid source-bound fuzz reports. The fuzz runner bounds corpus paths, file types and size. The release-tooling changes do not establish new target-device acceptance.


## [0.1.7] - Development line

### Maintenance

- Require bounded fuzzing on public release candidates, with source-bound reports and retained diagnostics; beta and ordinary CI do not run mutation campaigns.

### Upgrade

Use the documented update procedure and retain local configuration. Automated tests do not establish target-device acceptance.

### Security

Release qualification now requires isolated fuzzing against the candidate source. Report findings through SECURITY.md.

## [0.1.6] - Development line

### Fixed
- Preserve the stale-close valve latch while fresh tank readings recover inside
  the hysteresis band; respect the existing minimum interval before reopening
  below the start threshold.
- Give the Home Assistant bridge its own `dbus-pump-ha` supervisor and log names,
  avoiding the native Venus OS pump service restored at every boot.
- Install one persistent, idempotent boot hook with bounded supervisor retries;
  migrate only a positively owned legacy symlink and preserve device settings.
- Keep firmware service files and native stop markers untouched during install,
  restart, boot recovery and uninstall. Reject ambiguous service layouts.
- Require the firmware Python 3.12 runtime before stopping an existing worker.

### Documentation
- Describe autostart verification, native coexistence, migration and rollback
  limits, including the unchanged shutdown valve-close behavior.

### Maintenance

- Support explicit `DESTDIR` package staging and uninstall without live service actions, preserving operator-owned configuration.
- Treat Python test warnings as failures and apply broad Python lint checks with documented, narrow compatibility exceptions.

- Enable isolated keyless release signing and authenticated verification of the complete artifact inventory and reviewed source archive.

- Use SPDX license metadata and include LICENSE explicitly, removing the
  setuptools deprecation warning without changing the project license.

- Measure application code and release helpers with one
  explicit Python source inventory and an 80% statement-coverage gate.
- Exercise deterministic native packaging, untracked-file exclusion, required
  inputs, version validation and refusal to reuse stale output directories.
- Document governance, conduct, roadmap, security assurance and dated quality
  evidence, including the outstanding continuity requirement.

- Record test and build dependencies in `uv.lock` for reproducible Python checks, preserving the existing locked runtime versions.
- Separate manual callbacks and automatic valve commands from snapshot publication while preserving freshness deadlines and in-flight compensation.
- Publish reviewed release notes from the exact source commit used to build each candidate, preserving build provenance.
- Document contribution checks, confidential security reporting and the project-specific trust boundaries.

### Upgrade

The Home Assistant worker uses dbus-pump-ha rather than the native Venus OS pump supervisor. The installer preserves settings and only migrates a positively identified old service. Review the documented boot recovery and rollback limits before updating; native firmware pump service files remain untouched.

### Security

Private vulnerability reporting and response policy are documented in SECURITY.md. This maintenance update strengthens release evidence and review instructions; it does not replace deployment authentication, network isolation or independent equipment safeguards. No new project CVE is announced by these changes.

## [0.1.3] - 2026-09-12

### Fixed
- Defer native D-Bus name registration until all mandatory and device paths, configured initial values, and callbacks are ready. Register each private-bus service once.
- Publish the production service as disconnected until a valid source snapshot arrives; preserve control defaults and existing freshness deadlines.
- Verify native registration order, configured values, idempotence and failure before publication with isolated fake-bus regressions.

## 0.1.2

- Preserve request-start monotonic freshness so delayed replies cannot renew expired telemetry.

- Handle missing sensor values without interrupting the main-loop callback.
- Reject non-finite level/height and malformed HA template responses.
- Keep the existing monotonic stale-sensor deadline and manual mode priority; invalid measurements cannot refresh the deadline.
- Publish unavailable remaining volume for unknown or expired level instead of a false empty-tank value.
- Cover invalidity, the original stale-close timing, recovery, and installer tests from arbitrarily named worktrees.

## [Unreleased]

### Added
- `TANK_CAPACITY_LITERS` config → `/Capacity` on the tank service; GUIv2 now
  renders the gauge in liters.
- Remaining liters computed locally from the raw water-column sensor
  (`TANK_WATER_CM_ENTITY`) using configured tank geometry (`TANK_OFFSET_CM`,
  `TANK_RADIUS_CM`) — no HA-side template sensor; falls back to
  `Capacity × Level` when the raw sensor is unavailable.

## [Unreleased]

### Documentation
- README: full water data-flow diagram (HA sensors → dbus-pump → D-Bus → Cerbo
  MQTT topics → consumers) and valve hysteresis sequence diagram; consumer table.

## [0.1.0] - 2026-08-23

### Added
- HA-backed water tank/pump/valve D-Bus bridge for Venus OS.
- Three services: `com.victronenergy.tank.ha_tank<N>`, two `pump.startstop`
  instances (pump + city-water valve) with writable `/Mode`.
- Hysteresis valve automation (open ≤ START, close ≥ STOP), stale-sensor
  fail-safe (force CLOSED), manual `/Mode` override, anti-chatter interval,
  valve force-closed on SIGTERM/SIGINT.
- HA REST client with circuit breaker (5 failures → 60 s open), last-known
  values while unreachable, once/min error throttle.
- deploy.sh / update.sh / restart.sh trio; daemontools unit with multilog.
- CI via venus-os-ci-toolkit python workflow + secrets-template validation.

### Verified on device (Cerbo GX, Venus v3.75)
- All three services register; tank level live on MQTT
  (`N/<portal>/tank/21/Level`).
- Failure drill: HA unreachable → circuit breaker opens, `/Status` fault,
  `/Connected` 0; auto-recovery after restore.
- Keep-alive dump from laptop broker works (9255 msgs).

### Known limitations
- Round-trip control drill pending `switch.shutoff_valve` hardware back
  online (entity currently unavailable in HA; automation correctly refuses
  to command an unknown state).
