from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.admin_feedback import AdminFeedback


T = TypeVar("T", bound="ListAdminFeedbackResponse200")


@_attrs_define
class ListAdminFeedbackResponse200:
    """
    Attributes:
        items (list[AdminFeedback]):
        total (int): Feedback matching the filters
        open_count (int): All unhandled feedback, regardless of filters
    """

    items: list[AdminFeedback]
    total: int
    open_count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        total = self.total

        open_count = self.open_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "items": items,
                "total": total,
                "openCount": open_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.admin_feedback import AdminFeedback  # noqa: PLC0415

        _src = dict(src_dict)
        items = []
        _items = _src.pop("items")
        for items_item_data in _items:
            items_item = AdminFeedback.from_dict(items_item_data)

            items.append(items_item)

        total = _src.pop("total")

        open_count = _src.pop("openCount")

        list_admin_feedback_response_200 = cls(
            items=items,
            total=total,
            open_count=open_count,
        )

        list_admin_feedback_response_200.additional_properties = _src
        return list_admin_feedback_response_200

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
