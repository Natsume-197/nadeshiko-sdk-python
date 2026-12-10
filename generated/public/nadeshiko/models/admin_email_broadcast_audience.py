from typing import Literal

AdminEmailBroadcastAudience = Literal["ACTIVE_DAYS", "ALL_OPTED_IN", "PATRONS", "SPECIFIC_USERS"]

ADMIN_EMAIL_BROADCAST_AUDIENCE_VALUES: set[AdminEmailBroadcastAudience] = {
    "ACTIVE_DAYS",
    "ALL_OPTED_IN",
    "PATRONS",
    "SPECIFIC_USERS",
}


def check_admin_email_broadcast_audience(value: str) -> AdminEmailBroadcastAudience:
    if value in ADMIN_EMAIL_BROADCAST_AUDIENCE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ADMIN_EMAIL_BROADCAST_AUDIENCE_VALUES!r}"
    )
