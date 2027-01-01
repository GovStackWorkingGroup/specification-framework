from dataclasses import dataclass


@dataclass(frozen=True)
class Finding:
    """One place where the publication does not meet the requirement."""

    message: str
    file: str | None = None
    line: int | None = None


class NotRun(Exception):
    """The test cannot tell whether the requirement is met. It is never reported as met."""
