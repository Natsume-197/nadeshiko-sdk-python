from typing import Literal

SendAdminNotificationBroadcastResponse201Kind = Literal["admin-message", "site-announcement"]

SEND_ADMIN_NOTIFICATION_BROADCAST_RESPONSE_201_KIND_VALUES: set[
    SendAdminNotificationBroadcastResponse201Kind
] = {
    "admin-message",
    "site-announcement",
}


def check_send_admin_notification_broadcast_response_201_kind(
    value: str,
) -> SendAdminNotificationBroadcastResponse201Kind:
    if value in SEND_ADMIN_NOTIFICATION_BROADCAST_RESPONSE_201_KIND_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SEND_ADMIN_NOTIFICATION_BROADCAST_RESPONSE_201_KIND_VALUES!r}"
    )
