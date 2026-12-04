from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_grammar_index_response_200_level import (
    GetGrammarIndexResponse200Level,
    check_get_grammar_index_response_200_level,
)

if TYPE_CHECKING:
    from ..models.get_grammar_index_response_200_levels_item import (
        GetGrammarIndexResponse200LevelsItem,
    )
    from ..models.get_grammar_index_response_200_units_item import (
        GetGrammarIndexResponse200UnitsItem,
    )


T = TypeVar("T", bound="GetGrammarIndexResponse200")


@_attrs_define
class GetGrammarIndexResponse200:
    """
    Attributes:
        level (GetGrammarIndexResponse200Level):
        levels (list[GetGrammarIndexResponse200LevelsItem]): Levels that have lessons, N5 first.
        units (list[GetGrammarIndexResponse200UnitsItem]):
    """

    level: GetGrammarIndexResponse200Level
    levels: list[GetGrammarIndexResponse200LevelsItem]
    units: list[GetGrammarIndexResponse200UnitsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        level: str = self.level

        levels = []
        for levels_item_data in self.levels:
            levels_item = levels_item_data.to_dict()
            levels.append(levels_item)

        units = []
        for units_item_data in self.units:
            units_item = units_item_data.to_dict()
            units.append(units_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "level": level,
                "levels": levels,
                "units": units,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_grammar_index_response_200_levels_item import (
            GetGrammarIndexResponse200LevelsItem,  # noqa: PLC0415
        )
        from ..models.get_grammar_index_response_200_units_item import (
            GetGrammarIndexResponse200UnitsItem,  # noqa: PLC0415
        )

        _src = dict(src_dict)
        level = check_get_grammar_index_response_200_level(_src.pop("level"))

        levels = []
        _levels = _src.pop("levels")
        for levels_item_data in _levels:
            levels_item = GetGrammarIndexResponse200LevelsItem.from_dict(levels_item_data)

            levels.append(levels_item)

        units = []
        _units = _src.pop("units")
        for units_item_data in _units:
            units_item = GetGrammarIndexResponse200UnitsItem.from_dict(units_item_data)

            units.append(units_item)

        get_grammar_index_response_200 = cls(
            level=level,
            levels=levels,
            units=units,
        )

        get_grammar_index_response_200.additional_properties = _src
        return get_grammar_index_response_200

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
