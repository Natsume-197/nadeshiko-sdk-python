from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SearchFiltersGrammarWords")


@_attrs_define
class SearchFiltersGrammarWords:
    """Optional dictionary-form word per required grammar slug (for example, {"nagara":"食べる"}).
    Requires that word to host an occurrence of that grammar, rather than merely appear elsewhere
    in the sentence. Keys must also be in `grammar`; aliases resolve with their grammar point.
    Omit a key to allow any word. This does not change the free-text query or membership rules.

    """

    additional_properties: dict[str, str] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        _src = dict(src_dict)
        search_filters_grammar_words = cls()

        search_filters_grammar_words.additional_properties = _src
        return search_filters_grammar_words

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> str:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: str) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
