from typing import Literal

ListAdminNotificationBroadcastsResponse200ItemsItemKind = Literal[
    "admin-message", "site-announcement"
]

LIST_ADMIN_NOTIFICATION_BROADCASTS_RESPONSE_200_ITEMS_ITEM_KIND_VALUES: set[
    ListAdminNotificationBroadcastsResponse200ItemsItemKind
] = {
    "admin-message",
    "site-announcement",
}


def check_list_admin_notification_broadcasts_response_200_items_item_kind(
    value: str,
) -> ListAdminNotificationBroadcastsResponse200ItemsItemKind:
    if value in LIST_ADMIN_NOTIFICATION_BROADCASTS_RESPONSE_200_ITEMS_ITEM_KIND_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_ADMIN_NOTIFICATION_BROADCASTS_RESPONSE_200_ITEMS_ITEM_KIND_VALUES!r}"
    )
