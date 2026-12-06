from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetGrammarIndexResponse200UnitsItemPointsItem")


@_attrs_define
class GetGrammarIndexResponse200UnitsItemPointsItem:
    """
    Attributes:
        slug (str):  Example: te-mo-ii.
        pattern (str):  Example: 〜てもいい.
        meaning (str):  Example: may, it is fine to.
        order (int):
        sentences (int): Served sentences the point's rule matches.
        search (bool | Unset): Whether the point's rule is precise enough to filter search results.
        search_slug (str | Unset): The grammar slug to pass in `filters.grammar` (this slug or its `search_as` target).
            Example: te-mo-ii.
    """

    slug: str
    pattern: str
    meaning: str
    order: int
    sentences: int
    search: bool | Unset = UNSET
    search_slug: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        slug = self.slug

        pattern = self.pattern

        meaning = self.meaning

        order = self.order

        sentences = self.sentences

        search = self.search

        search_slug = self.search_slug

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "slug": slug,
                "pattern": pattern,
                "meaning": meaning,
                "order": order,
                "sentences": sentences,
            }
        )
        if search is not UNSET:
            field_dict["search"] = search
        if search_slug is not UNSET:
            field_dict["searchSlug"] = search_slug

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        _src = dict(src_dict)
        slug = _src.pop("slug")

        pattern = _src.pop("pattern")

        meaning = _src.pop("meaning")

        order = _src.pop("order")

        sentences = _src.pop("sentences")

        search = _src.pop("search", UNSET)

        search_slug = _src.pop("searchSlug", UNSET)

        get_grammar_index_response_200_units_item_points_item = cls(
            slug=slug,
            pattern=pattern,
            meaning=meaning,
            order=order,
            sentences=sentences,
            search=search,
            search_slug=search_slug,
        )

        get_grammar_index_response_200_units_item_points_item.additional_properties = _src
        return get_grammar_index_response_200_units_item_points_item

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
