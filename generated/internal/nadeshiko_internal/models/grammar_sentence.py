from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.segment import Segment


T = TypeVar("T", bound="GrammarSentence")


@_attrs_define
class GrammarSentence:
    """A sentence a grammar point's rule matched, with the span of the grammar in it.

    Attributes:
        segment (Segment): Segment with content, translations, search-related highlights, and media URLs
        b (int): Start of the grammar in `segment.textJa.content` (characters).
        e (int): End of the grammar, exclusive.
    """

    segment: Segment
    b: int
    e: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        segment = self.segment.to_dict()

        b = self.b

        e = self.e

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "segment": segment,
                "b": b,
                "e": e,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.segment import Segment  # noqa: PLC0415

        _src = dict(src_dict)
        segment = Segment.from_dict(_src.pop("segment"))

        b = _src.pop("b")

        e = _src.pop("e")

        grammar_sentence = cls(
            segment=segment,
            b=b,
            e=e,
        )

        grammar_sentence.additional_properties = _src
        return grammar_sentence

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
