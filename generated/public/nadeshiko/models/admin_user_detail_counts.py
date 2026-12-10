from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AdminUserDetailCounts")


@_attrs_define
class AdminUserDetailCounts:
    """
    Attributes:
        reports (int):
        requests (int):
        feedback (int):
        collections (int):
        api_keys (int):
    """

    reports: int
    requests: int
    feedback: int
    collections: int
    api_keys: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reports = self.reports

        requests = self.requests

        feedback = self.feedback

        collections = self.collections

        api_keys = self.api_keys

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "reports": reports,
                "requests": requests,
                "feedback": feedback,
                "collections": collections,
                "apiKeys": api_keys,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        _src = dict(src_dict)
        reports = _src.pop("reports")

        requests = _src.pop("requests")

        feedback = _src.pop("feedback")

        collections = _src.pop("collections")

        api_keys = _src.pop("apiKeys")

        admin_user_detail_counts = cls(
            reports=reports,
            requests=requests,
            feedback=feedback,
            collections=collections,
            api_keys=api_keys,
        )

        admin_user_detail_counts.additional_properties = _src
        return admin_user_detail_counts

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
