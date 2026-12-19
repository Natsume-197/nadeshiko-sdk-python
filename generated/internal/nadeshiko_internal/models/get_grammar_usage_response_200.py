from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GetGrammarUsageResponse200")


@_attrs_define
class GetGrammarUsageResponse200:
    """
    Attributes:
        day (str):
        unlimited (bool):
        limit (int):
        combos (list[str]):
    """

    day: str
    unlimited: bool
    limit: int
    combos: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        day = self.day

        unlimited = self.unlimited

        limit = self.limit

        combos = self.combos

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "day": day,
                "unlimited": unlimited,
                "limit": limit,
                "combos": combos,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        _src = dict(src_dict)
        day = _src.pop("day")

        unlimited = _src.pop("unlimited")

        limit = _src.pop("limit")

        combos = cast(list[str], _src.pop("combos"))

        get_grammar_usage_response_200 = cls(
            day=day,
            unlimited=unlimited,
            limit=limit,
            combos=combos,
        )

        get_grammar_usage_response_200.additional_properties = _src
        return get_grammar_usage_response_200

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
