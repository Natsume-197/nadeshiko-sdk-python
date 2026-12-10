from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PollOptionsItem")


@_attrs_define
class PollOptionsItem:
    """
    Attributes:
        id (UUID):
        label (str):
        vote_count (int | None): Accounts that picked this option; null while hidden.
    """

    id: UUID
    label: str
    vote_count: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        label = self.label

        vote_count: int | None
        vote_count = self.vote_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "label": label,
                "voteCount": vote_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        _src = dict(src_dict)
        id = UUID(_src.pop("id"))

        label = _src.pop("label")

        def _parse_vote_count(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        vote_count = _parse_vote_count(_src.pop("voteCount"))

        poll_options_item = cls(
            id=id,
            label=label,
            vote_count=vote_count,
        )

        poll_options_item.additional_properties = _src
        return poll_options_item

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
