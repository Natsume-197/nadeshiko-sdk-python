from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="UploadAdminEmailAssetResponse201")


@_attrs_define
class UploadAdminEmailAssetResponse201:
    """
    Attributes:
        id (UUID):
        url (str):
        mime_type (str):
        byte_size (int):
    """

    id: UUID
    url: str
    mime_type: str
    byte_size: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        url = self.url

        mime_type = self.mime_type

        byte_size = self.byte_size

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "url": url,
                "mimeType": mime_type,
                "byteSize": byte_size,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        _src = dict(src_dict)
        id = UUID(_src.pop("id"))

        url = _src.pop("url")

        mime_type = _src.pop("mimeType")

        byte_size = _src.pop("byteSize")

        upload_admin_email_asset_response_201 = cls(
            id=id,
            url=url,
            mime_type=mime_type,
            byte_size=byte_size,
        )

        upload_admin_email_asset_response_201.additional_properties = _src
        return upload_admin_email_asset_response_201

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
