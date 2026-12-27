from typing import Literal

ListAdminNotificationSettingsResponse200ItemsItemArea = Literal[
    "community", "lifecycle", "official", "study", "transactional", "words"
]

LIST_ADMIN_NOTIFICATION_SETTINGS_RESPONSE_200_ITEMS_ITEM_AREA_VALUES: set[
    ListAdminNotificationSettingsResponse200ItemsItemArea
] = {
    "community",
    "lifecycle",
    "official",
    "study",
    "transactional",
    "words",
}


def check_list_admin_notification_settings_response_200_items_item_area(
    value: str,
) -> ListAdminNotificationSettingsResponse200ItemsItemArea:
    if value in LIST_ADMIN_NOTIFICATION_SETTINGS_RESPONSE_200_ITEMS_ITEM_AREA_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_ADMIN_NOTIFICATION_SETTINGS_RESPONSE_200_ITEMS_ITEM_AREA_VALUES!r}"
    )
