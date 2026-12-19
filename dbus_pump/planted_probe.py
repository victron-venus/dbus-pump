"""Consumer-owned probe: a non-vendored path that must stay analysed."""


def planted_probe(value):
    """Nest one conditional inside another so SonarCloud reports python:S3358."""
    return 1 if value else 0 if value is None else -1
