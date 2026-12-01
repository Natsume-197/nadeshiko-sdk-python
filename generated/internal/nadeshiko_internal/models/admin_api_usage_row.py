from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.admin_api_usage_row_quota_source import (
    AdminApiUsageRowQuotaSource,
    check_admin_api_usage_row_quota_source,
)

T = TypeVar("T", bound="AdminApiUsageRow")


@_attrs_define
class AdminApiUsageRow:
    """
    Attributes:
        user_id (int):
        name (str):
        email (str):
        role (str):
        request_count (int):
        monthly_quota_limit (int): The limit in force now
        quota_source (AdminApiUsageRowQuotaSource):
        quota_override (int | None):
    """

    user_id: int
    name: str
    email: str
    role: str
    request_count: int
    monthly_quota_limit: int
    quota_source: AdminApiUsageRowQuotaSource
    quota_override: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        user_id = self.user_id

        name = self.name

        email = self.email

        role = self.role

        request_count = self.request_count

        monthly_quota_limit = self.monthly_quota_limit

        quota_source: str = self.quota_source

        quota_override: int | None
        quota_override = self.quota_override

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "userId": user_id,
                "name": name,
                "email": email,
                "role": role,
                "requestCount": request_count,
                "monthlyQuotaLimit": monthly_quota_limit,
                "quotaSource": quota_source,
                "quotaOverride": quota_override,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        _src = dict(src_dict)
        user_id = _src.pop("userId")

        name = _src.pop("name")

        email = _src.pop("email")

        role = _src.pop("role")

        request_count = _src.pop("requestCount")

        monthly_quota_limit = _src.pop("monthlyQuotaLimit")

        quota_source = check_admin_api_usage_row_quota_source(_src.pop("quotaSource"))

        def _parse_quota_override(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        quota_override = _parse_quota_override(_src.pop("quotaOverride"))

        admin_api_usage_row = cls(
            user_id=user_id,
            name=name,
            email=email,
            role=role,
            request_count=request_count,
            monthly_quota_limit=monthly_quota_limit,
            quota_source=quota_source,
            quota_override=quota_override,
        )

        admin_api_usage_row.additional_properties = _src
        return admin_api_usage_row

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
