from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_grammar_index_response_200_levels_item_level import (
    GetGrammarIndexResponse200LevelsItemLevel,
    check_get_grammar_index_response_200_levels_item_level,
)

T = TypeVar("T", bound="GetGrammarIndexResponse200LevelsItem")


@_attrs_define
class GetGrammarIndexResponse200LevelsItem:
    """
    Attributes:
        level (GetGrammarIndexResponse200LevelsItemLevel):
        points (int):
    """

    level: GetGrammarIndexResponse200LevelsItemLevel
    points: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        level: str = self.level

        points = self.points

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "level": level,
                "points": points,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        _src = dict(src_dict)
        level = check_get_grammar_index_response_200_levels_item_level(_src.pop("level"))

        points = _src.pop("points")

        get_grammar_index_response_200_levels_item = cls(
            level=level,
            points=points,
        )

        get_grammar_index_response_200_levels_item.additional_properties = _src
        return get_grammar_index_response_200_levels_item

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
