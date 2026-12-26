from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sentence_token_f_item import SentenceTokenFItem
    from ..models.sentence_token_inflection import SentenceTokenInflection
    from ..models.sentence_token_parts_item import SentenceTokenPartsItem


T = TypeVar("T", bound="SentenceToken")


@_attrs_define
class SentenceToken:
    """One word of a parsed sentence. Offsets count UTF-16 units, as JavaScript strings do.

    Attributes:
        s (str): As written in the sentence.
        d (str): Dictionary form.
        r (str): Reading, in katakana.
        b (int): Where it starts.
        e (int): Where it ends.
        p (str): UniDic part of speech.
        kind (str | Unset):
        pos_label (str | Unset):
        pt (str | Unset): Short part of speech, for the word lookup.
        parts (list[SentenceTokenPartsItem] | Unset):
        f (list[SentenceTokenFItem] | Unset): Ruby aligned to the word as written.
        inflection (SentenceTokenInflection | Unset):
    """

    s: str
    d: str
    r: str
    b: int
    e: int
    p: str
    kind: str | Unset = UNSET
    pos_label: str | Unset = UNSET
    pt: str | Unset = UNSET
    parts: list[SentenceTokenPartsItem] | Unset = UNSET
    f: list[SentenceTokenFItem] | Unset = UNSET
    inflection: SentenceTokenInflection | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        s = self.s

        d = self.d

        r = self.r

        b = self.b

        e = self.e

        p = self.p

        kind = self.kind

        pos_label = self.pos_label

        pt = self.pt

        parts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.parts, Unset):
            parts = []
            for parts_item_data in self.parts:
                parts_item = parts_item_data.to_dict()
                parts.append(parts_item)

        f: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.f, Unset):
            f = []
            for f_item_data in self.f:
                f_item = f_item_data.to_dict()
                f.append(f_item)

        inflection: dict[str, Any] | Unset = UNSET
        if not isinstance(self.inflection, Unset):
            inflection = self.inflection.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "s": s,
                "d": d,
                "r": r,
                "b": b,
                "e": e,
                "p": p,
            }
        )
        if kind is not UNSET:
            field_dict["kind"] = kind
        if pos_label is not UNSET:
            field_dict["posLabel"] = pos_label
        if pt is not UNSET:
            field_dict["pt"] = pt
        if parts is not UNSET:
            field_dict["parts"] = parts
        if f is not UNSET:
            field_dict["f"] = f
        if inflection is not UNSET:
            field_dict["inflection"] = inflection

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sentence_token_f_item import SentenceTokenFItem  # noqa: PLC0415
        from ..models.sentence_token_inflection import SentenceTokenInflection  # noqa: PLC0415
        from ..models.sentence_token_parts_item import SentenceTokenPartsItem  # noqa: PLC0415

        _src = dict(src_dict)
        s = _src.pop("s")

        d = _src.pop("d")

        r = _src.pop("r")

        b = _src.pop("b")

        e = _src.pop("e")

        p = _src.pop("p")

        kind = _src.pop("kind", UNSET)

        pos_label = _src.pop("posLabel", UNSET)

        pt = _src.pop("pt", UNSET)

        _parts = _src.pop("parts", UNSET)
        parts: list[SentenceTokenPartsItem] | Unset = UNSET
        if _parts is not UNSET:
            parts = []
            for parts_item_data in _parts:
                parts_item = SentenceTokenPartsItem.from_dict(parts_item_data)

                parts.append(parts_item)

        _f = _src.pop("f", UNSET)
        f: list[SentenceTokenFItem] | Unset = UNSET
        if _f is not UNSET:
            f = []
            for f_item_data in _f:
                f_item = SentenceTokenFItem.from_dict(f_item_data)

                f.append(f_item)

        _inflection = _src.pop("inflection", UNSET)
        inflection: SentenceTokenInflection | Unset
        if isinstance(_inflection, Unset):
            inflection = UNSET
        else:
            inflection = SentenceTokenInflection.from_dict(_inflection)

        sentence_token = cls(
            s=s,
            d=d,
            r=r,
            b=b,
            e=e,
            p=p,
            kind=kind,
            pos_label=pos_label,
            pt=pt,
            parts=parts,
            f=f,
            inflection=inflection,
        )

        sentence_token.additional_properties = _src
        return sentence_token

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
