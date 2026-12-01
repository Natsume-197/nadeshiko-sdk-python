from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ListAdminNotificationSettingsResponse200ItemsItemStats7D")


@_attrs_define
class ListAdminNotificationSettingsResponse200ItemsItemStats7D:
    """
    Attributes:
        site_sent (int):
        email_sent (int):
        email_failed (int):
    """

    site_sent: int
    email_sent: int
    email_failed: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        site_sent = self.site_sent

        email_sent = self.email_sent

        email_failed = self.email_failed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "siteSent": site_sent,
                "emailSent": email_sent,
                "emailFailed": email_failed,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        _src = dict(src_dict)
        site_sent = _src.pop("siteSent")

        email_sent = _src.pop("emailSent")

        email_failed = _src.pop("emailFailed")

        list_admin_notification_settings_response_200_items_item_stats_7d = cls(
            site_sent=site_sent,
            email_sent=email_sent,
            email_failed=email_failed,
        )

        list_admin_notification_settings_response_200_items_item_stats_7d.additional_properties = (
            _src
        )
        return list_admin_notification_settings_response_200_items_item_stats_7d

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
