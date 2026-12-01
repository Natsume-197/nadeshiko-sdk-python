from typing import Literal

SendAdminNotificationBroadcastResponse201Status = Literal["FAILED", "QUEUED", "SENDING", "SENT"]

SEND_ADMIN_NOTIFICATION_BROADCAST_RESPONSE_201_STATUS_VALUES: set[
    SendAdminNotificationBroadcastResponse201Status
] = {
    "FAILED",
    "QUEUED",
    "SENDING",
    "SENT",
}


def check_send_admin_notification_broadcast_response_201_status(
    value: str,
) -> SendAdminNotificationBroadcastResponse201Status:
    if value in SEND_ADMIN_NOTIFICATION_BROADCAST_RESPONSE_201_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SEND_ADMIN_NOTIFICATION_BROADCAST_RESPONSE_201_STATUS_VALUES!r}"
    )
