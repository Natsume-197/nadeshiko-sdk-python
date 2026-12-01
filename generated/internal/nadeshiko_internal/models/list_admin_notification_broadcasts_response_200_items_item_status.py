from typing import Literal

ListAdminNotificationBroadcastsResponse200ItemsItemStatus = Literal[
    "FAILED", "QUEUED", "SENDING", "SENT"
]

LIST_ADMIN_NOTIFICATION_BROADCASTS_RESPONSE_200_ITEMS_ITEM_STATUS_VALUES: set[
    ListAdminNotificationBroadcastsResponse200ItemsItemStatus
] = {
    "FAILED",
    "QUEUED",
    "SENDING",
    "SENT",
}


def check_list_admin_notification_broadcasts_response_200_items_item_status(
    value: str,
) -> ListAdminNotificationBroadcastsResponse200ItemsItemStatus:
    if value in LIST_ADMIN_NOTIFICATION_BROADCASTS_RESPONSE_200_ITEMS_ITEM_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_ADMIN_NOTIFICATION_BROADCASTS_RESPONSE_200_ITEMS_ITEM_STATUS_VALUES!r}"
    )
