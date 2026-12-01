from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.admin_api_usage_row import AdminApiUsageRow


T = TypeVar("T", bound="GetAdminApiUsageResponse200")


@_attrs_define
class GetAdminApiUsageResponse200:
    """
    Attributes:
        period (int):  Example: 202612.
        periods (list[int]): Periods with any usage, newest first (at most 12)
        total_requests (int): Calls billed across every account in the period
        total (int): Accounts with usage in the period
        items (list[AdminApiUsageRow]):
    """

    period: int
    periods: list[int]
    total_requests: int
    total: int
    items: list[AdminApiUsageRow]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        period = self.period

        periods = self.periods

        total_requests = self.total_requests

        total = self.total

        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "period": period,
                "periods": periods,
                "totalRequests": total_requests,
                "total": total,
                "items": items,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.admin_api_usage_row import AdminApiUsageRow  # noqa: PLC0415

        _src = dict(src_dict)
        period = _src.pop("period")

        periods = cast(list[int], _src.pop("periods"))

        total_requests = _src.pop("totalRequests")

        total = _src.pop("total")

        items = []
        _items = _src.pop("items")
        for items_item_data in _items:
            items_item = AdminApiUsageRow.from_dict(items_item_data)

            items.append(items_item)

        get_admin_api_usage_response_200 = cls(
            period=period,
            periods=periods,
            total_requests=total_requests,
            total=total,
            items=items,
        )

        get_admin_api_usage_response_200.additional_properties = _src
        return get_admin_api_usage_response_200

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
