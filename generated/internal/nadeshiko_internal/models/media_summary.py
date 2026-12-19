from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.category import Category, check_category
from ..types import UNSET, Unset

T = TypeVar("T", bound="MediaSummary")


@_attrs_define
class MediaSummary:
    """Slim media item returned by autocomplete with cover and release details

    Attributes:
        public_id (str): Public ID for the media Example: V1StGXR8_Z5d.
        slug (str): URL-friendly slug for the media Example: bakuman.
        name_ja (str): Original Japanese name of the media Example: バクマン。.
        name_romaji (str): Romaji transliteration of the media name Example: Bakuman..
        name_en (str): English name of the media Example: Bakuman..
        cover_url (str): Full URL to the cover image Example: https://cdn.example.com/media/anime/bakuman/cover.webp.
        category (Category): Media category type Example: ANIME.
        season_year (int | Unset): Release year
        airing_format (str | Unset): Format of the title, such as TV or MOVIE
        episode_count (int | Unset): Number of available episodes, chapters or videos
    """

    public_id: str
    slug: str
    name_ja: str
    name_romaji: str
    name_en: str
    cover_url: str
    category: Category
    season_year: int | Unset = UNSET
    airing_format: str | Unset = UNSET
    episode_count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        public_id = self.public_id

        slug = self.slug

        name_ja = self.name_ja

        name_romaji = self.name_romaji

        name_en = self.name_en

        cover_url = self.cover_url

        category: str = self.category

        season_year = self.season_year

        airing_format = self.airing_format

        episode_count = self.episode_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "publicId": public_id,
                "slug": slug,
                "nameJa": name_ja,
                "nameRomaji": name_romaji,
                "nameEn": name_en,
                "coverUrl": cover_url,
                "category": category,
            }
        )
        if season_year is not UNSET:
            field_dict["seasonYear"] = season_year
        if airing_format is not UNSET:
            field_dict["airingFormat"] = airing_format
        if episode_count is not UNSET:
            field_dict["episodeCount"] = episode_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        _src = dict(src_dict)
        public_id = _src.pop("publicId")

        slug = _src.pop("slug")

        name_ja = _src.pop("nameJa")

        name_romaji = _src.pop("nameRomaji")

        name_en = _src.pop("nameEn")

        cover_url = _src.pop("coverUrl")

        category = check_category(_src.pop("category"))

        season_year = _src.pop("seasonYear", UNSET)

        airing_format = _src.pop("airingFormat", UNSET)

        episode_count = _src.pop("episodeCount", UNSET)

        media_summary = cls(
            public_id=public_id,
            slug=slug,
            name_ja=name_ja,
            name_romaji=name_romaji,
            name_en=name_en,
            cover_url=cover_url,
            category=category,
            season_year=season_year,
            airing_format=airing_format,
            episode_count=episode_count,
        )

        media_summary.additional_properties = _src
        return media_summary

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
