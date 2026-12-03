from typing import Literal

CreateAdminPollBodyAudience = Literal["ALL", "PATRONS"]

CREATE_ADMIN_POLL_BODY_AUDIENCE_VALUES: set[CreateAdminPollBodyAudience] = {
    "ALL",
    "PATRONS",
}


def check_create_admin_poll_body_audience(value: str) -> CreateAdminPollBodyAudience:
    if value in CREATE_ADMIN_POLL_BODY_AUDIENCE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_ADMIN_POLL_BODY_AUDIENCE_VALUES!r}"
    )
