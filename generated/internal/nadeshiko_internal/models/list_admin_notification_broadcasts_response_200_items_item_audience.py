from typing import Literal

ListAdminNotificationBroadcastsResponse200ItemsItemAudience = Literal["ALL", "PATRONS", "USER"]

LIST_ADMIN_NOTIFICATION_BROADCASTS_RESPONSE_200_ITEMS_ITEM_AUDIENCE_VALUES: set[
    ListAdminNotificationBroadcastsResponse200ItemsItemAudience
] = {
    "ALL",
    "PATRONS",
    "USER",
}


def check_list_admin_notification_broadcasts_response_200_items_item_audience(
    value: str,
) -> ListAdminNotificationBroadcastsResponse200ItemsItemAudience:
    if value in LIST_ADMIN_NOTIFICATION_BROADCASTS_RESPONSE_200_ITEMS_ITEM_AUDIENCE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_ADMIN_NOTIFICATION_BROADCASTS_RESPONSE_200_ITEMS_ITEM_AUDIENCE_VALUES!r}"
    )
