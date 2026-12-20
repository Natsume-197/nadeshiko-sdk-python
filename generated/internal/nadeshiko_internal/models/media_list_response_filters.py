from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="MediaListResponseFilters")


@_attrs_define
class MediaListResponseFilters:
    """Available filter values for the selected category

    Attributes:
        genres (list[str]):
        tags (list[str]):
        studios (list[str]):
        years (list[int]):
        seasons (list[str]):
        formats (list[str]):
    """

    genres: list[str]
    tags: list[str]
    studios: list[str]
    years: list[int]
    seasons: list[str]
    formats: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        genres = self.genres

        tags = self.tags

        studios = self.studios

        years = self.years

        seasons = self.seasons

        formats = self.formats

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "genres": genres,
                "tags": tags,
                "studios": studios,
                "years": years,
                "seasons": seasons,
                "formats": formats,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        _src = dict(src_dict)
        genres = cast(list[str], _src.pop("genres"))

        tags = cast(list[str], _src.pop("tags"))

        studios = cast(list[str], _src.pop("studios"))

        years = cast(list[int], _src.pop("years"))

        seasons = cast(list[str], _src.pop("seasons"))

        formats = cast(list[str], _src.pop("formats"))

        media_list_response_filters = cls(
            genres=genres,
            tags=tags,
            studios=studios,
            years=years,
            seasons=seasons,
            formats=formats,
        )

        media_list_response_filters.additional_properties = _src
        return media_list_response_filters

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
