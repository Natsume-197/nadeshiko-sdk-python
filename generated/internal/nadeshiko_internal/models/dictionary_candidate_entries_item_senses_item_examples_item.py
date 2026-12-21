from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DictionaryCandidateEntriesItemSensesItemExamplesItem")


@_attrs_define
class DictionaryCandidateEntriesItemSensesItemExamplesItem:
    """
    Attributes:
        ja (str):
        en (str):
        text (str | Unset):
    """

    ja: str
    en: str
    text: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ja = self.ja

        en = self.en

        text = self.text

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "ja": ja,
                "en": en,
            }
        )
        if text is not UNSET:
            field_dict["text"] = text

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        _src = dict(src_dict)
        ja = _src.pop("ja")

        en = _src.pop("en")

        text = _src.pop("text", UNSET)

        dictionary_candidate_entries_item_senses_item_examples_item = cls(
            ja=ja,
            en=en,
            text=text,
        )

        dictionary_candidate_entries_item_senses_item_examples_item.additional_properties = _src
        return dictionary_candidate_entries_item_senses_item_examples_item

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
