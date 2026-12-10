from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AdminDictionariesOverviewArtifacts")


@_attrs_define
class AdminDictionariesOverviewArtifacts:
    """
    Attributes:
        ready (int):
        processing (int):
        failed (int):
        zip_bytes (int): Uploaded zips, summed over stored files
        indexed_bytes (int): Indexed databases, summed over stored files
    """

    ready: int
    processing: int
    failed: int
    zip_bytes: int
    indexed_bytes: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ready = self.ready

        processing = self.processing

        failed = self.failed

        zip_bytes = self.zip_bytes

        indexed_bytes = self.indexed_bytes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "ready": ready,
                "processing": processing,
                "failed": failed,
                "zipBytes": zip_bytes,
                "indexedBytes": indexed_bytes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        _src = dict(src_dict)
        ready = _src.pop("ready")

        processing = _src.pop("processing")

        failed = _src.pop("failed")

        zip_bytes = _src.pop("zipBytes")

        indexed_bytes = _src.pop("indexedBytes")

        admin_dictionaries_overview_artifacts = cls(
            ready=ready,
            processing=processing,
            failed=failed,
            zip_bytes=zip_bytes,
            indexed_bytes=indexed_bytes,
        )

        admin_dictionaries_overview_artifacts.additional_properties = _src
        return admin_dictionaries_overview_artifacts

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
