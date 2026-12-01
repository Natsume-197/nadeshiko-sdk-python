from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.list_admin_notification_settings_response_200_items_item_param_fields_item_type import (
    ListAdminNotificationSettingsResponse200ItemsItemParamFieldsItemType,
    check_list_admin_notification_settings_response_200_items_item_param_fields_item_type,
)

T = TypeVar("T", bound="ListAdminNotificationSettingsResponse200ItemsItemParamFieldsItem")


@_attrs_define
class ListAdminNotificationSettingsResponse200ItemsItemParamFieldsItem:
    """
    Attributes:
        key (str):
        label (str):
        description (str):
        type_ (ListAdminNotificationSettingsResponse200ItemsItemParamFieldsItemType):
        min_ (float):
        max_ (float):
    """

    key: str
    label: str
    description: str
    type_: ListAdminNotificationSettingsResponse200ItemsItemParamFieldsItemType
    min_: float
    max_: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        label = self.label

        description = self.description

        type_: str = self.type_

        min_ = self.min_

        max_ = self.max_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "label": label,
                "description": description,
                "type": type_,
                "min": min_,
                "max": max_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        _src = dict(src_dict)
        key = _src.pop("key")

        label = _src.pop("label")

        description = _src.pop("description")

        type_ = (
            check_list_admin_notification_settings_response_200_items_item_param_fields_item_type(
                _src.pop("type")
            )
        )

        min_ = _src.pop("min")

        max_ = _src.pop("max")

        list_admin_notification_settings_response_200_items_item_param_fields_item = cls(
            key=key,
            label=label,
            description=description,
            type_=type_,
            min_=min_,
            max_=max_,
        )

        list_admin_notification_settings_response_200_items_item_param_fields_item.additional_properties = _src
        return list_admin_notification_settings_response_200_items_item_param_fields_item

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
