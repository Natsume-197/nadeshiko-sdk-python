from typing import Literal

ListAdminNotificationSettingsResponse200ItemsItemTrigger = Literal["admin", "cron", "realtime"]

LIST_ADMIN_NOTIFICATION_SETTINGS_RESPONSE_200_ITEMS_ITEM_TRIGGER_VALUES: set[
    ListAdminNotificationSettingsResponse200ItemsItemTrigger
] = {
    "admin",
    "cron",
    "realtime",
}


def check_list_admin_notification_settings_response_200_items_item_trigger(
    value: str,
) -> ListAdminNotificationSettingsResponse200ItemsItemTrigger:
    if value in LIST_ADMIN_NOTIFICATION_SETTINGS_RESPONSE_200_ITEMS_ITEM_TRIGGER_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_ADMIN_NOTIFICATION_SETTINGS_RESPONSE_200_ITEMS_ITEM_TRIGGER_VALUES!r}"
    )
