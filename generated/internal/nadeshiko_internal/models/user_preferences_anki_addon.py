from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UserPreferencesAnkiAddon")


@_attrs_define
class UserPreferencesAnkiAddon:
    """What a linked Anki (the add-on) keeps up to date by itself: the reader's
    words, and the answers of the words they also study here. Absent means both.

        Attributes:
            words (bool | Unset):
            reviews (bool | Unset):
    """

    words: bool | Unset = UNSET
    reviews: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        words = self.words

        reviews = self.reviews

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if words is not UNSET:
            field_dict["words"] = words
        if reviews is not UNSET:
            field_dict["reviews"] = reviews

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        _src = dict(src_dict)
        words = _src.pop("words", UNSET)

        reviews = _src.pop("reviews", UNSET)

        user_preferences_anki_addon = cls(
            words=words,
            reviews=reviews,
        )

        user_preferences_anki_addon.additional_properties = _src
        return user_preferences_anki_addon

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
