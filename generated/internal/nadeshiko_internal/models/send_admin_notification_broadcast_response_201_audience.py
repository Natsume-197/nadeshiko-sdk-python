from typing import Literal

SendAdminNotificationBroadcastResponse201Audience = Literal["ALL", "PATRONS", "USER"]

SEND_ADMIN_NOTIFICATION_BROADCAST_RESPONSE_201_AUDIENCE_VALUES: set[
    SendAdminNotificationBroadcastResponse201Audience
] = {
    "ALL",
    "PATRONS",
    "USER",
}


def check_send_admin_notification_broadcast_response_201_audience(
    value: str,
) -> SendAdminNotificationBroadcastResponse201Audience:
    if value in SEND_ADMIN_NOTIFICATION_BROADCAST_RESPONSE_201_AUDIENCE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SEND_ADMIN_NOTIFICATION_BROADCAST_RESPONSE_201_AUDIENCE_VALUES!r}"
    )
