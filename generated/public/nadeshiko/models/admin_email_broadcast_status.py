from typing import Literal

AdminEmailBroadcastStatus = Literal["CANCELLED", "DRAFT", "FAILED", "SENDING", "SENT"]

ADMIN_EMAIL_BROADCAST_STATUS_VALUES: set[AdminEmailBroadcastStatus] = {
    "CANCELLED",
    "DRAFT",
    "FAILED",
    "SENDING",
    "SENT",
}


def check_admin_email_broadcast_status(value: str) -> AdminEmailBroadcastStatus:
    if value in ADMIN_EMAIL_BROADCAST_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ADMIN_EMAIL_BROADCAST_STATUS_VALUES!r}"
    )
