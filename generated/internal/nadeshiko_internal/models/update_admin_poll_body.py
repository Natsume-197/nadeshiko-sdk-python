from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.update_admin_poll_body_audience import (
    UpdateAdminPollBodyAudience,
    check_update_admin_poll_body_audience,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateAdminPollBody")


@_attrs_define
class UpdateAdminPollBody:
    """
    Attributes:
        question (str | Unset):
        options (list[str] | Unset):
        multiple (bool | Unset):
        audience (UpdateAdminPollBodyAudience | Unset):
        closes_at (datetime.datetime | None | Unset):
        close_now (bool | Unset):
    """

    question: str | Unset = UNSET
    options: list[str] | Unset = UNSET
    multiple: bool | Unset = UNSET
    audience: UpdateAdminPollBodyAudience | Unset = UNSET
    closes_at: datetime.datetime | None | Unset = UNSET
    close_now: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        question = self.question

        options: list[str] | Unset = UNSET
        if not isinstance(self.options, Unset):
            options = self.options

        multiple = self.multiple

        audience: str | Unset = UNSET
        if not isinstance(self.audience, Unset):
            audience = self.audience

        closes_at: None | str | Unset
        if isinstance(self.closes_at, Unset):
            closes_at = UNSET
        elif isinstance(self.closes_at, datetime.datetime):
            closes_at = self.closes_at.isoformat()
        else:
            closes_at = self.closes_at

        close_now = self.close_now

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if question is not UNSET:
            field_dict["question"] = question
        if options is not UNSET:
            field_dict["options"] = options
        if multiple is not UNSET:
            field_dict["multiple"] = multiple
        if audience is not UNSET:
            field_dict["audience"] = audience
        if closes_at is not UNSET:
            field_dict["closesAt"] = closes_at
        if close_now is not UNSET:
            field_dict["closeNow"] = close_now

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        _src = dict(src_dict)
        question = _src.pop("question", UNSET)

        options = cast(list[str], _src.pop("options", UNSET))

        multiple = _src.pop("multiple", UNSET)

        _audience = _src.pop("audience", UNSET)
        audience: UpdateAdminPollBodyAudience | Unset
        if isinstance(_audience, Unset):
            audience = UNSET
        else:
            audience = check_update_admin_poll_body_audience(_audience)

        def _parse_closes_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                closes_at_type_0 = datetime.datetime.fromisoformat(data)

                return closes_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        closes_at = _parse_closes_at(_src.pop("closesAt", UNSET))

        close_now = _src.pop("closeNow", UNSET)

        update_admin_poll_body = cls(
            question=question,
            options=options,
            multiple=multiple,
            audience=audience,
            closes_at=closes_at,
            close_now=close_now,
        )

        update_admin_poll_body.additional_properties = _src
        return update_admin_poll_body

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
