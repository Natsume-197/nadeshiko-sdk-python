from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_dictionary_vocabulary_response_200_level import (
    GetDictionaryVocabularyResponse200Level,
    check_get_dictionary_vocabulary_response_200_level,
)

if TYPE_CHECKING:
    from ..models.get_dictionary_vocabulary_response_200_levels_item import (
        GetDictionaryVocabularyResponse200LevelsItem,
    )
    from ..models.get_dictionary_vocabulary_response_200_words_item import (
        GetDictionaryVocabularyResponse200WordsItem,
    )


T = TypeVar("T", bound="GetDictionaryVocabularyResponse200")


@_attrs_define
class GetDictionaryVocabularyResponse200:
    """
    Attributes:
        level (GetDictionaryVocabularyResponse200Level):
        levels (list[GetDictionaryVocabularyResponse200LevelsItem]): Every level with its word count, N5 first.
        words (list[GetDictionaryVocabularyResponse200WordsItem]): The most frequent in our corpus first, then the rest
            in kana order.
    """

    level: GetDictionaryVocabularyResponse200Level
    levels: list[GetDictionaryVocabularyResponse200LevelsItem]
    words: list[GetDictionaryVocabularyResponse200WordsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        level: str = self.level

        levels = []
        for levels_item_data in self.levels:
            levels_item = levels_item_data.to_dict()
            levels.append(levels_item)

        words = []
        for words_item_data in self.words:
            words_item = words_item_data.to_dict()
            words.append(words_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "level": level,
                "levels": levels,
                "words": words,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_dictionary_vocabulary_response_200_levels_item import (
            GetDictionaryVocabularyResponse200LevelsItem,  # noqa: PLC0415
        )
        from ..models.get_dictionary_vocabulary_response_200_words_item import (
            GetDictionaryVocabularyResponse200WordsItem,  # noqa: PLC0415
        )

        _src = dict(src_dict)
        level = check_get_dictionary_vocabulary_response_200_level(_src.pop("level"))

        levels = []
        _levels = _src.pop("levels")
        for levels_item_data in _levels:
            levels_item = GetDictionaryVocabularyResponse200LevelsItem.from_dict(levels_item_data)

            levels.append(levels_item)

        words = []
        _words = _src.pop("words")
        for words_item_data in _words:
            words_item = GetDictionaryVocabularyResponse200WordsItem.from_dict(words_item_data)

            words.append(words_item)

        get_dictionary_vocabulary_response_200 = cls(
            level=level,
            levels=levels,
            words=words,
        )

        get_dictionary_vocabulary_response_200.additional_properties = _src
        return get_dictionary_vocabulary_response_200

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
