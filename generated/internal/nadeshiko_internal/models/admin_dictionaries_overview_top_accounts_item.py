from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AdminDictionariesOverviewTopAccountsItem")


@_attrs_define
class AdminDictionariesOverviewTopAccountsItem:
    """
    Attributes:
        user_id (int):
        name (str):
        email (str):
        dictionaries (int):
        indexed_bytes (int):
    """

    user_id: int
    name: str
    email: str
    dictionaries: int
    indexed_bytes: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        user_id = self.user_id

        name = self.name

        email = self.email

        dictionaries = self.dictionaries

        indexed_bytes = self.indexed_bytes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "userId": user_id,
                "name": name,
                "email": email,
                "dictionaries": dictionaries,
                "indexedBytes": indexed_bytes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        _src = dict(src_dict)
        user_id = _src.pop("userId")

        name = _src.pop("name")

        email = _src.pop("email")

        dictionaries = _src.pop("dictionaries")

        indexed_bytes = _src.pop("indexedBytes")

        admin_dictionaries_overview_top_accounts_item = cls(
            user_id=user_id,
            name=name,
            email=email,
            dictionaries=dictionaries,
            indexed_bytes=indexed_bytes,
        )

        admin_dictionaries_overview_top_accounts_item.additional_properties = _src
        return admin_dictionaries_overview_top_accounts_item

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
