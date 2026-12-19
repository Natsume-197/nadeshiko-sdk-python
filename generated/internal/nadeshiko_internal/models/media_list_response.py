from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cursor_pagination import CursorPagination
    from ..models.media import Media
    from ..models.media_global_stats import MediaGlobalStats
    from ..models.media_list_response_filters import MediaListResponseFilters


T = TypeVar("T", bound="MediaListResponse")


@_attrs_define
class MediaListResponse:
    """
    Attributes:
        media (list[Media]):
        pagination (CursorPagination): Opaque cursor pagination metadata
        stats (MediaGlobalStats): Global corpus totals across all media
        filters (MediaListResponseFilters | Unset): Available filter values for the selected category
    """

    media: list[Media]
    pagination: CursorPagination
    stats: MediaGlobalStats
    filters: MediaListResponseFilters | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        media = []
        for media_item_data in self.media:
            media_item = media_item_data.to_dict()
            media.append(media_item)

        pagination = self.pagination.to_dict()

        stats = self.stats.to_dict()

        filters: dict[str, Any] | Unset = UNSET
        if not isinstance(self.filters, Unset):
            filters = self.filters.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "media": media,
                "pagination": pagination,
                "stats": stats,
            }
        )
        if filters is not UNSET:
            field_dict["filters"] = filters

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cursor_pagination import CursorPagination  # noqa: PLC0415
        from ..models.media import Media  # noqa: PLC0415
        from ..models.media_global_stats import MediaGlobalStats  # noqa: PLC0415
        from ..models.media_list_response_filters import MediaListResponseFilters  # noqa: PLC0415

        _src = dict(src_dict)
        media = []
        _media = _src.pop("media")
        for media_item_data in _media:
            media_item = Media.from_dict(media_item_data)

            media.append(media_item)

        pagination = CursorPagination.from_dict(_src.pop("pagination"))

        stats = MediaGlobalStats.from_dict(_src.pop("stats"))

        _filters = _src.pop("filters", UNSET)
        filters: MediaListResponseFilters | Unset
        if isinstance(_filters, Unset):
            filters = UNSET
        else:
            filters = MediaListResponseFilters.from_dict(_filters)

        media_list_response = cls(
            media=media,
            pagination=pagination,
            stats=stats,
            filters=filters,
        )

        media_list_response.additional_properties = _src
        return media_list_response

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
