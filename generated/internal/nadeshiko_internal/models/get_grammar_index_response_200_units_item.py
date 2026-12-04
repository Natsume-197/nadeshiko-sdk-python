from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_grammar_index_response_200_units_item_points_item import (
        GetGrammarIndexResponse200UnitsItemPointsItem,
    )


T = TypeVar("T", bound="GetGrammarIndexResponse200UnitsItem")


@_attrs_define
class GetGrammarIndexResponse200UnitsItem:
    """
    Attributes:
        number (int):
        title (str):
        points (list[GetGrammarIndexResponse200UnitsItemPointsItem]):
    """

    number: int
    title: str
    points: list[GetGrammarIndexResponse200UnitsItemPointsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        number = self.number

        title = self.title

        points = []
        for points_item_data in self.points:
            points_item = points_item_data.to_dict()
            points.append(points_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "number": number,
                "title": title,
                "points": points,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_grammar_index_response_200_units_item_points_item import (
            GetGrammarIndexResponse200UnitsItemPointsItem,  # noqa: PLC0415
        )

        _src = dict(src_dict)
        number = _src.pop("number")

        title = _src.pop("title")

        points = []
        _points = _src.pop("points")
        for points_item_data in _points:
            points_item = GetGrammarIndexResponse200UnitsItemPointsItem.from_dict(points_item_data)

            points.append(points_item)

        get_grammar_index_response_200_units_item = cls(
            number=number,
            title=title,
            points=points,
        )

        get_grammar_index_response_200_units_item.additional_properties = _src
        return get_grammar_index_response_200_units_item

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
