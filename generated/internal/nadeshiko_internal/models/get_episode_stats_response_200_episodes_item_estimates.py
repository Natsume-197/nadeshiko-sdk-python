from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GetEpisodeStatsResponse200EpisodesItemEstimates")


@_attrs_define
class GetEpisodeStatsResponse200EpisodesItemEstimates:
    """Word coverage (percent) of a reader who knows our N most frequent words.

    Attributes:
        k1000 (float):
        k3000 (float):
        k5000 (float):
        k10000 (float):
    """

    k1000: float
    k3000: float
    k5000: float
    k10000: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        k1000 = self.k1000

        k3000 = self.k3000

        k5000 = self.k5000

        k10000 = self.k10000

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "k1000": k1000,
                "k3000": k3000,
                "k5000": k5000,
                "k10000": k10000,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        _src = dict(src_dict)
        k1000 = _src.pop("k1000")

        k3000 = _src.pop("k3000")

        k5000 = _src.pop("k5000")

        k10000 = _src.pop("k10000")

        get_episode_stats_response_200_episodes_item_estimates = cls(
            k1000=k1000,
            k3000=k3000,
            k5000=k5000,
            k10000=k10000,
        )

        get_episode_stats_response_200_episodes_item_estimates.additional_properties = _src
        return get_episode_stats_response_200_episodes_item_estimates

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
