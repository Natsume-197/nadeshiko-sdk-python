from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_dictionary_vocabulary_response_200_levels_item_level import (
    GetDictionaryVocabularyResponse200LevelsItemLevel,
    check_get_dictionary_vocabulary_response_200_levels_item_level,
)

T = TypeVar("T", bound="GetDictionaryVocabularyResponse200LevelsItem")


@_attrs_define
class GetDictionaryVocabularyResponse200LevelsItem:
    """
    Attributes:
        level (GetDictionaryVocabularyResponse200LevelsItemLevel):
        count (int):  Example: 673.
    """

    level: GetDictionaryVocabularyResponse200LevelsItemLevel
    count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        level: str = self.level

        count = self.count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "level": level,
                "count": count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        _src = dict(src_dict)
        level = check_get_dictionary_vocabulary_response_200_levels_item_level(_src.pop("level"))

        count = _src.pop("count")

        get_dictionary_vocabulary_response_200_levels_item = cls(
            level=level,
            count=count,
        )

        get_dictionary_vocabulary_response_200_levels_item.additional_properties = _src
        return get_dictionary_vocabulary_response_200_levels_item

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
