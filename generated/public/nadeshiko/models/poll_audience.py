from typing import Literal

PollAudience = Literal["ALL", "PATRONS"]

POLL_AUDIENCE_VALUES: set[PollAudience] = {
    "ALL",
    "PATRONS",
}


def check_poll_audience(value: str) -> PollAudience:
    if value in POLL_AUDIENCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POLL_AUDIENCE_VALUES!r}")
