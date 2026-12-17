from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_episode_stats_response_200_episodes_item_difficulty import (
    GetEpisodeStatsResponse200EpisodesItemDifficulty,
    check_get_episode_stats_response_200_episodes_item_difficulty,
)

if TYPE_CHECKING:
    from ..models.get_episode_stats_response_200_episodes_item_estimates import (
        GetEpisodeStatsResponse200EpisodesItemEstimates,
    )


T = TypeVar("T", bound="GetEpisodeStatsResponse200EpisodesItem")


@_attrs_define
class GetEpisodeStatsResponse200EpisodesItem:
    """
    Attributes:
        episode (int):
        segments (int):
        duration_ms (int): End of the last segment.
        speech_ms (int): Time the segments last, so roughly how long people speak.
        words (int): Word occurrences, each word once per segment.
        unique_words (int):
        chars_per_minute (int): Japanese characters per minute of speech.
        average_segment_chars (float):
        estimates (GetEpisodeStatsResponse200EpisodesItemEstimates): Word coverage (percent) of a reader who knows our N
            most frequent words.
        difficulty (GetEpisodeStatsResponse200EpisodesItemDifficulty):
        thumbnail_url (None | str): Image of a safe segment past the opening.
    """

    episode: int
    segments: int
    duration_ms: int
    speech_ms: int
    words: int
    unique_words: int
    chars_per_minute: int
    average_segment_chars: float
    estimates: GetEpisodeStatsResponse200EpisodesItemEstimates
    difficulty: GetEpisodeStatsResponse200EpisodesItemDifficulty
    thumbnail_url: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        episode = self.episode

        segments = self.segments

        duration_ms = self.duration_ms

        speech_ms = self.speech_ms

        words = self.words

        unique_words = self.unique_words

        chars_per_minute = self.chars_per_minute

        average_segment_chars = self.average_segment_chars

        estimates = self.estimates.to_dict()

        difficulty: str = self.difficulty

        thumbnail_url: None | str
        thumbnail_url = self.thumbnail_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "episode": episode,
                "segments": segments,
                "durationMs": duration_ms,
                "speechMs": speech_ms,
                "words": words,
                "uniqueWords": unique_words,
                "charsPerMinute": chars_per_minute,
                "averageSegmentChars": average_segment_chars,
                "estimates": estimates,
                "difficulty": difficulty,
                "thumbnailUrl": thumbnail_url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_episode_stats_response_200_episodes_item_estimates import (
            GetEpisodeStatsResponse200EpisodesItemEstimates,  # noqa: PLC0415
        )

        _src = dict(src_dict)
        episode = _src.pop("episode")

        segments = _src.pop("segments")

        duration_ms = _src.pop("durationMs")

        speech_ms = _src.pop("speechMs")

        words = _src.pop("words")

        unique_words = _src.pop("uniqueWords")

        chars_per_minute = _src.pop("charsPerMinute")

        average_segment_chars = _src.pop("averageSegmentChars")

        estimates = GetEpisodeStatsResponse200EpisodesItemEstimates.from_dict(_src.pop("estimates"))

        difficulty = check_get_episode_stats_response_200_episodes_item_difficulty(
            _src.pop("difficulty")
        )

        def _parse_thumbnail_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        thumbnail_url = _parse_thumbnail_url(_src.pop("thumbnailUrl"))

        get_episode_stats_response_200_episodes_item = cls(
            episode=episode,
            segments=segments,
            duration_ms=duration_ms,
            speech_ms=speech_ms,
            words=words,
            unique_words=unique_words,
            chars_per_minute=chars_per_minute,
            average_segment_chars=average_segment_chars,
            estimates=estimates,
            difficulty=difficulty,
            thumbnail_url=thumbnail_url,
        )

        get_episode_stats_response_200_episodes_item.additional_properties = _src
        return get_episode_stats_response_200_episodes_item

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
