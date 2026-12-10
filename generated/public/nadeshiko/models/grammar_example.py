from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.segment import Segment


T = TypeVar("T", bound="GrammarExample")


@_attrs_define
class GrammarExample:
    """The sentence chosen for one slot of a lesson (a structure row or a usage example).

    Attributes:
        slot (str): `standard.N`, `formal.N` or `usage.N.M`. Example: standard.0.
        segment (Segment): Segment with content, translations, search-related highlights, and media URLs
        b (int):
        e (int):
    """

    slot: str
    segment: Segment
    b: int
    e: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        slot = self.slot

        segment = self.segment.to_dict()

        b = self.b

        e = self.e

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "slot": slot,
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
        slot = _src.pop("slot")

        segment = Segment.from_dict(_src.pop("segment"))

        b = _src.pop("b")

        e = _src.pop("e")

        grammar_example = cls(
            slot=slot,
            segment=segment,
            b=b,
            e=e,
        )

        grammar_example.additional_properties = _src
        return grammar_example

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
