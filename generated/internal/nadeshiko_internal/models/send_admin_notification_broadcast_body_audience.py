from typing import Literal

SendAdminNotificationBroadcastBodyAudience = Literal["ALL", "PATRONS", "USER"]

SEND_ADMIN_NOTIFICATION_BROADCAST_BODY_AUDIENCE_VALUES: set[
    SendAdminNotificationBroadcastBodyAudience
] = {
    "ALL",
    "PATRONS",
    "USER",
}


def check_send_admin_notification_broadcast_body_audience(
    value: str,
) -> SendAdminNotificationBroadcastBodyAudience:
    if value in SEND_ADMIN_NOTIFICATION_BROADCAST_BODY_AUDIENCE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SEND_ADMIN_NOTIFICATION_BROADCAST_BODY_AUDIENCE_VALUES!r}"
    )
