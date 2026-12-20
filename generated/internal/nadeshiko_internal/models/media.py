from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.category import Category, check_category
from ..models.media_airing_format import MediaAiringFormat, check_media_airing_format
from ..models.media_airing_status import MediaAiringStatus, check_media_airing_status
from ..models.media_season_name import MediaSeasonName, check_media_season_name
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.external_id import ExternalId


T = TypeVar("T", bound="Media")


@_attrs_define
class Media:
    """Media entry with full metadata

    Attributes:
        public_id (str): Public ID for the media (use this in public URLs) Example: V1StGXR8_Z5d.
        slug (str): URL-friendly slug for the media Example: bakuman.
        external_ids (ExternalId): External IDs for this media, keyed by source. Responses always carry every source as
            a key, with null for absent mappings. In requests `asin` and `mal` may be omitted, so clients that predate it
            keep working.
        name_ja (str): Original Japanese name of the media Example: バクマン。.
        name_romaji (str): Romaji transliteration of the media name Example: Bakuman..
        name_en (str): English name of the media Example: Bakuman..
        airing_format (MediaAiringFormat): Format of the media release Example: TV.
        airing_status (MediaAiringStatus): Current airing status Example: FINISHED.
        genres (list[str]): List of genres associated with the media Example: ['Comedy', 'Drama', 'Romance', 'Slice of
            Life'].
        cover_url (str): Full URL to the cover image Example: https://cdn.example.com/media/anime/bakuman/cover.webp.
        banner_url (str): Full URL to the banner image Example: https://cdn.example.com/media/anime/bakuman/banner.webp.
        start_date (datetime.date): Start date of the media (first airing/release) Example: 2010-10-02.
        end_date (datetime.date | None): End date of the media (last airing/release) Example: 2011-04-02.
        category (Category): Media category type Example: ANIME.
        segment_count (int): Total number of subtitle segments available Example: 1234.
        episode_count (int): Total number of episodes available Example: 25.
        studio (None | str): Animation studio that produced the media Example: J.C.STAFF.
        season_name (MediaSeasonName): Airing season label for the media Example: FALL.
        season_year (int): Airing year for the media Example: 2010.
        tags (list[str] | Unset): Spoiler-free descriptive tags associated with the media (e.g. from AniList or
            Audnexus) Example: ['Band', 'Cute Girls Doing Cute Things', 'Female Protagonist'].
        updated_at (datetime.datetime | None | Unset): When this entry was last modified. Distinct from the airing dates
            above,
            which describe the work; this describes the record, and is what the sitemap
            publishes as `lastmod` so crawlers can tell a changed title from an
            untouched one. Null for a row never updated since the column was added.
             Example: 2026-08-14T09:12:44.000Z.
        character_count (int | None | Unset): Total Japanese character count across active segments Example: 122713.
        word_count (int | None | Unset): Total countable word occurrences across active segments Example: 28291.
        unique_word_count (int | None | Unset): Distinct countable words across active segments Example: 6259.
        avg_sentence_length (float | None | Unset): Average Japanese character length per active segment Example: 16.3.
        avg_difficulty (int | None | Unset): Average estimated difficulty score across active segments Example: 1850.
        difficulty_score (float | None | Unset): Composite title-level difficulty on a 1.0-10.0 scale combining
            vocabulary tail, N2/N1 grammar density, sentence length, and lexical richness Example: 6.4.
        anilist_score (int | None | Unset): AniList average user score (0-100) when available Example: 86.
        anilist_popularity (int | None | Unset): AniList popularity count (users with this title on their list) when
            available Example: 142350.
        chars_per_minute (int | None | Unset): Average Japanese characters spoken per minute of dialogue Example: 342.
        speech_speed (int | None | Unset): Relative speaking speed on a 1-10 scale compared against other titles in the
            same category Example: 6.
        duration_ms (int | None | Unset): Total runtime duration in milliseconds across all episodes/chapters when
            available Example: 34560000.
        description (None | str | Unset): Short synopsis or description of the media Example: A slice-of-life comedy
            following the daily adventures of a five-year-old girl..
    """

    public_id: str
    slug: str
    external_ids: ExternalId
    name_ja: str
    name_romaji: str
    name_en: str
    airing_format: MediaAiringFormat
    airing_status: MediaAiringStatus
    genres: list[str]
    cover_url: str
    banner_url: str
    start_date: datetime.date
    end_date: datetime.date | None
    category: Category
    segment_count: int
    episode_count: int
    studio: None | str
    season_name: MediaSeasonName
    season_year: int
    tags: list[str] | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    character_count: int | None | Unset = UNSET
    word_count: int | None | Unset = UNSET
    unique_word_count: int | None | Unset = UNSET
    avg_sentence_length: float | None | Unset = UNSET
    avg_difficulty: int | None | Unset = UNSET
    difficulty_score: float | None | Unset = UNSET
    anilist_score: int | None | Unset = UNSET
    anilist_popularity: int | None | Unset = UNSET
    chars_per_minute: int | None | Unset = UNSET
    speech_speed: int | None | Unset = UNSET
    duration_ms: int | None | Unset = UNSET
    description: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        public_id = self.public_id

        slug = self.slug

        external_ids = self.external_ids.to_dict()

        name_ja = self.name_ja

        name_romaji = self.name_romaji

        name_en = self.name_en

        airing_format: str = self.airing_format

        airing_status: str = self.airing_status

        genres = self.genres

        cover_url = self.cover_url

        banner_url = self.banner_url

        start_date = self.start_date.isoformat()

        end_date: None | str
        if isinstance(self.end_date, datetime.date):
            end_date = self.end_date.isoformat()
        else:
            end_date = self.end_date

        category: str = self.category

        segment_count = self.segment_count

        episode_count = self.episode_count

        studio: None | str
        studio = self.studio

        season_name: str = self.season_name

        season_year = self.season_year

        tags: list[str] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        character_count: int | None | Unset
        if isinstance(self.character_count, Unset):
            character_count = UNSET
        else:
            character_count = self.character_count

        word_count: int | None | Unset
        if isinstance(self.word_count, Unset):
            word_count = UNSET
        else:
            word_count = self.word_count

        unique_word_count: int | None | Unset
        if isinstance(self.unique_word_count, Unset):
            unique_word_count = UNSET
        else:
            unique_word_count = self.unique_word_count

        avg_sentence_length: float | None | Unset
        if isinstance(self.avg_sentence_length, Unset):
            avg_sentence_length = UNSET
        else:
            avg_sentence_length = self.avg_sentence_length

        avg_difficulty: int | None | Unset
        if isinstance(self.avg_difficulty, Unset):
            avg_difficulty = UNSET
        else:
            avg_difficulty = self.avg_difficulty

        difficulty_score: float | None | Unset
        if isinstance(self.difficulty_score, Unset):
            difficulty_score = UNSET
        else:
            difficulty_score = self.difficulty_score

        anilist_score: int | None | Unset
        if isinstance(self.anilist_score, Unset):
            anilist_score = UNSET
        else:
            anilist_score = self.anilist_score

        anilist_popularity: int | None | Unset
        if isinstance(self.anilist_popularity, Unset):
            anilist_popularity = UNSET
        else:
            anilist_popularity = self.anilist_popularity

        chars_per_minute: int | None | Unset
        if isinstance(self.chars_per_minute, Unset):
            chars_per_minute = UNSET
        else:
            chars_per_minute = self.chars_per_minute

        speech_speed: int | None | Unset
        if isinstance(self.speech_speed, Unset):
            speech_speed = UNSET
        else:
            speech_speed = self.speech_speed

        duration_ms: int | None | Unset
        if isinstance(self.duration_ms, Unset):
            duration_ms = UNSET
        else:
            duration_ms = self.duration_ms

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "publicId": public_id,
                "slug": slug,
                "externalIds": external_ids,
                "nameJa": name_ja,
                "nameRomaji": name_romaji,
                "nameEn": name_en,
                "airingFormat": airing_format,
                "airingStatus": airing_status,
                "genres": genres,
                "coverUrl": cover_url,
                "bannerUrl": banner_url,
                "startDate": start_date,
                "endDate": end_date,
                "category": category,
                "segmentCount": segment_count,
                "episodeCount": episode_count,
                "studio": studio,
                "seasonName": season_name,
                "seasonYear": season_year,
            }
        )
        if tags is not UNSET:
            field_dict["tags"] = tags
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if character_count is not UNSET:
            field_dict["characterCount"] = character_count
        if word_count is not UNSET:
            field_dict["wordCount"] = word_count
        if unique_word_count is not UNSET:
            field_dict["uniqueWordCount"] = unique_word_count
        if avg_sentence_length is not UNSET:
            field_dict["avgSentenceLength"] = avg_sentence_length
        if avg_difficulty is not UNSET:
            field_dict["avgDifficulty"] = avg_difficulty
        if difficulty_score is not UNSET:
            field_dict["difficultyScore"] = difficulty_score
        if anilist_score is not UNSET:
            field_dict["anilistScore"] = anilist_score
        if anilist_popularity is not UNSET:
            field_dict["anilistPopularity"] = anilist_popularity
        if chars_per_minute is not UNSET:
            field_dict["charsPerMinute"] = chars_per_minute
        if speech_speed is not UNSET:
            field_dict["speechSpeed"] = speech_speed
        if duration_ms is not UNSET:
            field_dict["durationMs"] = duration_ms
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.external_id import ExternalId  # noqa: PLC0415

        _src = dict(src_dict)
        public_id = _src.pop("publicId")

        slug = _src.pop("slug")

        external_ids = ExternalId.from_dict(_src.pop("externalIds"))

        name_ja = _src.pop("nameJa")

        name_romaji = _src.pop("nameRomaji")

        name_en = _src.pop("nameEn")

        airing_format = check_media_airing_format(_src.pop("airingFormat"))

        airing_status = check_media_airing_status(_src.pop("airingStatus"))

        genres = cast(list[str], _src.pop("genres"))

        cover_url = _src.pop("coverUrl")

        banner_url = _src.pop("bannerUrl")

        start_date = datetime.date.fromisoformat(_src.pop("startDate"))

        def _parse_end_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_date_type_0 = datetime.date.fromisoformat(data)

                return end_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        end_date = _parse_end_date(_src.pop("endDate"))

        category = check_category(_src.pop("category"))

        segment_count = _src.pop("segmentCount")

        episode_count = _src.pop("episodeCount")

        def _parse_studio(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        studio = _parse_studio(_src.pop("studio"))

        season_name = check_media_season_name(_src.pop("seasonName"))

        season_year = _src.pop("seasonYear")

        tags = cast(list[str], _src.pop("tags", UNSET))

        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(_src.pop("updatedAt", UNSET))

        def _parse_character_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        character_count = _parse_character_count(_src.pop("characterCount", UNSET))

        def _parse_word_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        word_count = _parse_word_count(_src.pop("wordCount", UNSET))

        def _parse_unique_word_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        unique_word_count = _parse_unique_word_count(_src.pop("uniqueWordCount", UNSET))

        def _parse_avg_sentence_length(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        avg_sentence_length = _parse_avg_sentence_length(_src.pop("avgSentenceLength", UNSET))

        def _parse_avg_difficulty(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        avg_difficulty = _parse_avg_difficulty(_src.pop("avgDifficulty", UNSET))

        def _parse_difficulty_score(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        difficulty_score = _parse_difficulty_score(_src.pop("difficultyScore", UNSET))

        def _parse_anilist_score(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        anilist_score = _parse_anilist_score(_src.pop("anilistScore", UNSET))

        def _parse_anilist_popularity(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        anilist_popularity = _parse_anilist_popularity(_src.pop("anilistPopularity", UNSET))

        def _parse_chars_per_minute(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        chars_per_minute = _parse_chars_per_minute(_src.pop("charsPerMinute", UNSET))

        def _parse_speech_speed(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        speech_speed = _parse_speech_speed(_src.pop("speechSpeed", UNSET))

        def _parse_duration_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        duration_ms = _parse_duration_ms(_src.pop("durationMs", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(_src.pop("description", UNSET))

        media = cls(
            public_id=public_id,
            slug=slug,
            external_ids=external_ids,
            name_ja=name_ja,
            name_romaji=name_romaji,
            name_en=name_en,
            airing_format=airing_format,
            airing_status=airing_status,
            genres=genres,
            cover_url=cover_url,
            banner_url=banner_url,
            start_date=start_date,
            end_date=end_date,
            category=category,
            segment_count=segment_count,
            episode_count=episode_count,
            studio=studio,
            season_name=season_name,
            season_year=season_year,
            tags=tags,
            updated_at=updated_at,
            character_count=character_count,
            word_count=word_count,
            unique_word_count=unique_word_count,
            avg_sentence_length=avg_sentence_length,
            avg_difficulty=avg_difficulty,
            difficulty_score=difficulty_score,
            anilist_score=anilist_score,
            anilist_popularity=anilist_popularity,
            chars_per_minute=chars_per_minute,
            speech_speed=speech_speed,
            duration_ms=duration_ms,
            description=description,
        )

        media.additional_properties = _src
        return media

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
