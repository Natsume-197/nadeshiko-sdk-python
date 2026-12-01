from typing import Literal

SendAdminNotificationBroadcastBodyKind = Literal["admin-message", "site-announcement"]

SEND_ADMIN_NOTIFICATION_BROADCAST_BODY_KIND_VALUES: set[SendAdminNotificationBroadcastBodyKind] = {
    "admin-message",
    "site-announcement",
}


def check_send_admin_notification_broadcast_body_kind(
    value: str,
) -> SendAdminNotificationBroadcastBodyKind:
    if value in SEND_ADMIN_NOTIFICATION_BROADCAST_BODY_KIND_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SEND_ADMIN_NOTIFICATION_BROADCAST_BODY_KIND_VALUES!r}"
    )
