from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.segment_text_ja_match_spans_item_kind import (
    SegmentTextJaMatchSpansItemKind,
    check_segment_text_ja_match_spans_item_kind,
)

T = TypeVar("T", bound="SegmentTextJaMatchSpansItem")


@_attrs_define
class SegmentTextJaMatchSpansItem:
    """
    Attributes:
        b (int):
        e (int):
        kind (SegmentTextJaMatchSpansItemKind):
    """

    b: int
    e: int
    kind: SegmentTextJaMatchSpansItemKind
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        b = self.b

        e = self.e

        kind: str = self.kind

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "b": b,
                "e": e,
                "kind": kind,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        _src = dict(src_dict)
        b = _src.pop("b")

        e = _src.pop("e")

        kind = check_segment_text_ja_match_spans_item_kind(_src.pop("kind"))

        segment_text_ja_match_spans_item = cls(
            b=b,
            e=e,
            kind=kind,
        )

        segment_text_ja_match_spans_item.additional_properties = _src
        return segment_text_ja_match_spans_item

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
