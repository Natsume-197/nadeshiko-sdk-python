from typing import Literal

CreateAdminEmailBroadcastBodyAudience = Literal[
    "ACTIVE_DAYS", "ALL_OPTED_IN", "PATRONS", "SPECIFIC_USERS"
]

CREATE_ADMIN_EMAIL_BROADCAST_BODY_AUDIENCE_VALUES: set[CreateAdminEmailBroadcastBodyAudience] = {
    "ACTIVE_DAYS",
    "ALL_OPTED_IN",
    "PATRONS",
    "SPECIFIC_USERS",
}


def check_create_admin_email_broadcast_body_audience(
    value: str,
) -> CreateAdminEmailBroadcastBodyAudience:
    if value in CREATE_ADMIN_EMAIL_BROADCAST_BODY_AUDIENCE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_ADMIN_EMAIL_BROADCAST_BODY_AUDIENCE_VALUES!r}"
    )
