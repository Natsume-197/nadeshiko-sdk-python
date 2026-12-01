from typing import Literal

UpdateAdminEmailBroadcastBodyAudience = Literal[
    "ACTIVE_DAYS", "ALL_OPTED_IN", "PATRONS", "SPECIFIC_USERS"
]

UPDATE_ADMIN_EMAIL_BROADCAST_BODY_AUDIENCE_VALUES: set[UpdateAdminEmailBroadcastBodyAudience] = {
    "ACTIVE_DAYS",
    "ALL_OPTED_IN",
    "PATRONS",
    "SPECIFIC_USERS",
}


def check_update_admin_email_broadcast_body_audience(
    value: str,
) -> UpdateAdminEmailBroadcastBodyAudience:
    if value in UPDATE_ADMIN_EMAIL_BROADCAST_BODY_AUDIENCE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {UPDATE_ADMIN_EMAIL_BROADCAST_BODY_AUDIENCE_VALUES!r}"
    )
