from typing import Literal

ListAdminNotificationSettingsResponse200ItemsItemParamFieldsItemType = Literal["integer", "number"]

LIST_ADMIN_NOTIFICATION_SETTINGS_RESPONSE_200_ITEMS_ITEM_PARAM_FIELDS_ITEM_TYPE_VALUES: set[
    ListAdminNotificationSettingsResponse200ItemsItemParamFieldsItemType
] = {
    "integer",
    "number",
}


def check_list_admin_notification_settings_response_200_items_item_param_fields_item_type(
    value: str,
) -> ListAdminNotificationSettingsResponse200ItemsItemParamFieldsItemType:
    if (
        value
        in LIST_ADMIN_NOTIFICATION_SETTINGS_RESPONSE_200_ITEMS_ITEM_PARAM_FIELDS_ITEM_TYPE_VALUES
    ):
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_ADMIN_NOTIFICATION_SETTINGS_RESPONSE_200_ITEMS_ITEM_PARAM_FIELDS_ITEM_TYPE_VALUES!r}"
    )
