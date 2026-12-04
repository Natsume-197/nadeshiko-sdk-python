from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_dictionary_vocabulary_response_200_words_item_furigana_type_0_item import (
        GetDictionaryVocabularyResponse200WordsItemFuriganaType0Item,
    )


T = TypeVar("T", bound="GetDictionaryVocabularyResponse200WordsItem")


@_attrs_define
class GetDictionaryVocabularyResponse200WordsItem:
    """
    Attributes:
        id (str):  Example: jmdict:1587040.
        headword (str): Its most common kanji spelling, or kana when it is usually written in kana. Example: 言う.
        reading (None | str): The kana reading, when the headword has kanji. Example: いう.
        furigana (list[GetDictionaryVocabularyResponse200WordsItemFuriganaType0Item] | None): The headword split into
            runs, ruby over each kanji run.
        gloss (None | str):  Example: to say; to call.
        frequency (int | None): Rank in our corpus, 1 being the most frequent word. Example: 3.
    """

    id: str
    headword: str
    reading: None | str
    furigana: list[GetDictionaryVocabularyResponse200WordsItemFuriganaType0Item] | None
    gloss: None | str
    frequency: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        headword = self.headword

        reading: None | str
        reading = self.reading

        furigana: list[dict[str, Any]] | None
        if isinstance(self.furigana, list):
            furigana = []
            for furigana_type_0_item_data in self.furigana:
                furigana_type_0_item = furigana_type_0_item_data.to_dict()
                furigana.append(furigana_type_0_item)

        else:
            furigana = self.furigana

        gloss: None | str
        gloss = self.gloss

        frequency: int | None
        frequency = self.frequency

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "headword": headword,
                "reading": reading,
                "furigana": furigana,
                "gloss": gloss,
                "frequency": frequency,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_dictionary_vocabulary_response_200_words_item_furigana_type_0_item import (
            GetDictionaryVocabularyResponse200WordsItemFuriganaType0Item,  # noqa: PLC0415
        )

        _src = dict(src_dict)
        id = _src.pop("id")

        headword = _src.pop("headword")

        def _parse_reading(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reading = _parse_reading(_src.pop("reading"))

        def _parse_furigana(
            data: object,
        ) -> list[GetDictionaryVocabularyResponse200WordsItemFuriganaType0Item] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                furigana_type_0 = []
                _furigana_type_0 = data
                for furigana_type_0_item_data in _furigana_type_0:
                    furigana_type_0_item = (
                        GetDictionaryVocabularyResponse200WordsItemFuriganaType0Item.from_dict(
                            furigana_type_0_item_data
                        )
                    )

                    furigana_type_0.append(furigana_type_0_item)

                return furigana_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[GetDictionaryVocabularyResponse200WordsItemFuriganaType0Item] | None, data
            )

        furigana = _parse_furigana(_src.pop("furigana"))

        def _parse_gloss(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        gloss = _parse_gloss(_src.pop("gloss"))

        def _parse_frequency(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        frequency = _parse_frequency(_src.pop("frequency"))

        get_dictionary_vocabulary_response_200_words_item = cls(
            id=id,
            headword=headword,
            reading=reading,
            furigana=furigana,
            gloss=gloss,
            frequency=frequency,
        )

        get_dictionary_vocabulary_response_200_words_item.additional_properties = _src
        return get_dictionary_vocabulary_response_200_words_item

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
