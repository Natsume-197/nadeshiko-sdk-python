from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.dictionary_candidate import DictionaryCandidate


T = TypeVar("T", bound="ReverseDictionaryLookupResponse200")


@_attrs_define
class ReverseDictionaryLookupResponse200:
    """
    Attributes:
        candidates (list[DictionaryCandidate]): Best first; empty when no word means it.
    """

    candidates: list[DictionaryCandidate]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        candidates = []
        for candidates_item_data in self.candidates:
            candidates_item = candidates_item_data.to_dict()
            candidates.append(candidates_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "candidates": candidates,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dictionary_candidate import DictionaryCandidate  # noqa: PLC0415

        _src = dict(src_dict)
        candidates = []
        _candidates = _src.pop("candidates")
        for candidates_item_data in _candidates:
            candidates_item = DictionaryCandidate.from_dict(candidates_item_data)

            candidates.append(candidates_item)

        reverse_dictionary_lookup_response_200 = cls(
            candidates=candidates,
        )

        reverse_dictionary_lookup_response_200.additional_properties = _src
        return reverse_dictionary_lookup_response_200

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
