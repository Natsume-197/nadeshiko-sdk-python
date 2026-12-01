from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="EstimateAdminEmailBroadcastBodyAudienceParams")


@_attrs_define
class EstimateAdminEmailBroadcastBodyAudienceParams:
    """
    Attributes:
        active_days (int | Unset):
        user_ids (list[int] | Unset):
    """

    active_days: int | Unset = UNSET
    user_ids: list[int] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        active_days = self.active_days

        user_ids: list[int] | Unset = UNSET
        if not isinstance(self.user_ids, Unset):
            user_ids = self.user_ids

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if active_days is not UNSET:
            field_dict["activeDays"] = active_days
        if user_ids is not UNSET:
            field_dict["userIds"] = user_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        _src = dict(src_dict)
        active_days = _src.pop("activeDays", UNSET)

        user_ids = cast(list[int], _src.pop("userIds", UNSET))

        estimate_admin_email_broadcast_body_audience_params = cls(
            active_days=active_days,
            user_ids=user_ids,
        )

        estimate_admin_email_broadcast_body_audience_params.additional_properties = _src
        return estimate_admin_email_broadcast_body_audience_params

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
