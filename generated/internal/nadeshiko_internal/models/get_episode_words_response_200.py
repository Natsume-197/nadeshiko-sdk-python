from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_episode_words_response_200_unlisted_item import (
        GetEpisodeWordsResponse200UnlistedItem,
    )
    from ..models.get_episode_words_response_200_words_item import (
        GetEpisodeWordsResponse200WordsItem,
    )


T = TypeVar("T", bound="GetEpisodeWordsResponse200")


@_attrs_define
class GetEpisodeWordsResponse200:
    """
    Attributes:
        episode (int):
        segments (int):
        duration_ms (int):
        words (list[GetEpisodeWordsResponse200WordsItem]):
        unlisted (list[GetEpisodeWordsResponse200UnlistedItem]): Words the dictionary no longer lists; they still count
            in coverage.
    """

    episode: int
    segments: int
    duration_ms: int
    words: list[GetEpisodeWordsResponse200WordsItem]
    unlisted: list[GetEpisodeWordsResponse200UnlistedItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        episode = self.episode

        segments = self.segments

        duration_ms = self.duration_ms

        words = []
        for words_item_data in self.words:
            words_item = words_item_data.to_dict()
            words.append(words_item)

        unlisted = []
        for unlisted_item_data in self.unlisted:
            unlisted_item = unlisted_item_data.to_dict()
            unlisted.append(unlisted_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "episode": episode,
                "segments": segments,
                "durationMs": duration_ms,
                "words": words,
                "unlisted": unlisted,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_episode_words_response_200_unlisted_item import (
            GetEpisodeWordsResponse200UnlistedItem,  # noqa: PLC0415
        )
        from ..models.get_episode_words_response_200_words_item import (
            GetEpisodeWordsResponse200WordsItem,  # noqa: PLC0415
        )

        _src = dict(src_dict)
        episode = _src.pop("episode")

        segments = _src.pop("segments")

        duration_ms = _src.pop("durationMs")

        words = []
        _words = _src.pop("words")
        for words_item_data in _words:
            words_item = GetEpisodeWordsResponse200WordsItem.from_dict(words_item_data)

            words.append(words_item)

        unlisted = []
        _unlisted = _src.pop("unlisted")
        for unlisted_item_data in _unlisted:
            unlisted_item = GetEpisodeWordsResponse200UnlistedItem.from_dict(unlisted_item_data)

            unlisted.append(unlisted_item)

        get_episode_words_response_200 = cls(
            episode=episode,
            segments=segments,
            duration_ms=duration_ms,
            words=words,
            unlisted=unlisted,
        )

        get_episode_words_response_200.additional_properties = _src
        return get_episode_words_response_200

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
