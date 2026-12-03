from typing import Literal

UpdateAdminPollBodyAudience = Literal["ALL", "PATRONS"]

UPDATE_ADMIN_POLL_BODY_AUDIENCE_VALUES: set[UpdateAdminPollBodyAudience] = {
    "ALL",
    "PATRONS",
}


def check_update_admin_poll_body_audience(value: str) -> UpdateAdminPollBodyAudience:
    if value in UPDATE_ADMIN_POLL_BODY_AUDIENCE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {UPDATE_ADMIN_POLL_BODY_AUDIENCE_VALUES!r}"
    )
