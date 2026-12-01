from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ListAdminNotificationSettingsResponse200ItemsItemChannels")


@_attrs_define
class ListAdminNotificationSettingsResponse200ItemsItemChannels:
    """
    Attributes:
        site (bool):
        email (bool):
    """

    site: bool
    email: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        site = self.site

        email = self.email

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "site": site,
                "email": email,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        _src = dict(src_dict)
        site = _src.pop("site")

        email = _src.pop("email")

        list_admin_notification_settings_response_200_items_item_channels = cls(
            site=site,
            email=email,
        )

        list_admin_notification_settings_response_200_items_item_channels.additional_properties = (
            _src
        )
        return list_admin_notification_settings_response_200_items_item_channels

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
