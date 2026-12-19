from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_episode_words_response_200_words_item_furigana_type_0_item import (
        GetEpisodeWordsResponse200WordsItemFuriganaType0Item,
    )


T = TypeVar("T", bound="GetEpisodeWordsResponse200WordsItem")


@_attrs_define
class GetEpisodeWordsResponse200WordsItem:
    """
    Attributes:
        id (int): Dictionary word id, the id the reader's vocabulary uses.
        headword (str):
        reading (None | str):
        furigana (list[GetEpisodeWordsResponse200WordsItemFuriganaType0Item] | None):
        gloss (None | str):
        frequency (int | None): Rank in our corpus, 1 being the most frequent word.
        name (bool): A person's or place's name.
        kana (bool): Written in kana only.
        count (int): Segments of the episode that say it.
        times (list[int]): Start (ms) of each of those segments, in order.
        segments (list[str]): Public ids of up to three segments that show it best, in order.
        first_episode (int):
        series_episodes (int): Episodes of the title that say it.
        jlpt (int | None | Unset):
        pos (list[str] | Unset): Dictionary part-of-speech tags across senses.
    """

    id: int
    headword: str
    reading: None | str
    furigana: list[GetEpisodeWordsResponse200WordsItemFuriganaType0Item] | None
    gloss: None | str
    frequency: int | None
    name: bool
    kana: bool
    count: int
    times: list[int]
    segments: list[str]
    first_episode: int
    series_episodes: int
    jlpt: int | None | Unset = UNSET
    pos: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        headword = self.headword

        reading: None | str
        reading = self.reading

        furigana: list[dict[str, Any]] | None
        if isinstance(self.furigana, list):
            furigana = []
            for furigana_type_0_item_data in self.furigana:
                furigana_type_0_item = furigana_type_0_item_data.to_dict()
                furigana.append(furigana_type_0_item)

        else:
            furigana = self.furigana

        gloss: None | str
        gloss = self.gloss

        frequency: int | None
        frequency = self.frequency

        name = self.name

        kana = self.kana

        count = self.count

        times = self.times

        segments = self.segments

        first_episode = self.first_episode

        series_episodes = self.series_episodes

        jlpt: int | None | Unset
        if isinstance(self.jlpt, Unset):
            jlpt = UNSET
        else:
            jlpt = self.jlpt

        pos: list[str] | Unset = UNSET
        if not isinstance(self.pos, Unset):
            pos = self.pos

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "headword": headword,
                "reading": reading,
                "furigana": furigana,
                "gloss": gloss,
                "frequency": frequency,
                "name": name,
                "kana": kana,
                "count": count,
                "times": times,
                "segments": segments,
                "firstEpisode": first_episode,
                "seriesEpisodes": series_episodes,
            }
        )
        if jlpt is not UNSET:
            field_dict["jlpt"] = jlpt
        if pos is not UNSET:
            field_dict["pos"] = pos

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_episode_words_response_200_words_item_furigana_type_0_item import (
            GetEpisodeWordsResponse200WordsItemFuriganaType0Item,  # noqa: PLC0415
        )

        _src = dict(src_dict)
        id = _src.pop("id")

        headword = _src.pop("headword")

        def _parse_reading(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reading = _parse_reading(_src.pop("reading"))

        def _parse_furigana(
            data: object,
        ) -> list[GetEpisodeWordsResponse200WordsItemFuriganaType0Item] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                furigana_type_0 = []
                _furigana_type_0 = data
                for furigana_type_0_item_data in _furigana_type_0:
                    furigana_type_0_item = (
                        GetEpisodeWordsResponse200WordsItemFuriganaType0Item.from_dict(
                            furigana_type_0_item_data
                        )
                    )

                    furigana_type_0.append(furigana_type_0_item)

                return furigana_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[GetEpisodeWordsResponse200WordsItemFuriganaType0Item] | None, data)

        furigana = _parse_furigana(_src.pop("furigana"))

        def _parse_gloss(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        gloss = _parse_gloss(_src.pop("gloss"))

        def _parse_frequency(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        frequency = _parse_frequency(_src.pop("frequency"))

        name = _src.pop("name")

        kana = _src.pop("kana")

        count = _src.pop("count")

        times = cast(list[int], _src.pop("times"))

        segments = cast(list[str], _src.pop("segments"))

        first_episode = _src.pop("firstEpisode")

        series_episodes = _src.pop("seriesEpisodes")

        def _parse_jlpt(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        jlpt = _parse_jlpt(_src.pop("jlpt", UNSET))

        pos = cast(list[str], _src.pop("pos", UNSET))

        get_episode_words_response_200_words_item = cls(
            id=id,
            headword=headword,
            reading=reading,
            furigana=furigana,
            gloss=gloss,
            frequency=frequency,
            name=name,
            kana=kana,
            count=count,
            times=times,
            segments=segments,
            first_episode=first_episode,
            series_episodes=series_episodes,
            jlpt=jlpt,
            pos=pos,
        )

        get_episode_words_response_200_words_item.additional_properties = _src
        return get_episode_words_response_200_words_item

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
