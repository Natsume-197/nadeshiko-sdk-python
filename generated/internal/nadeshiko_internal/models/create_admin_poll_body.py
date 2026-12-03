from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_admin_poll_body_audience import (
    CreateAdminPollBodyAudience,
    check_create_admin_poll_body_audience,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateAdminPollBody")


@_attrs_define
class CreateAdminPollBody:
    """
    Attributes:
        question (str):
        options (list[str]):
        multiple (bool | Unset):  Default: False.
        audience (CreateAdminPollBodyAudience | Unset):  Default: 'ALL'.
        closes_at (datetime.datetime | None | Unset):
    """

    question: str
    options: list[str]
    multiple: bool | Unset = False
    audience: CreateAdminPollBodyAudience | Unset = "ALL"
    closes_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        question = self.question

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

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "question": question,
                "options": options,
            }
        )
        if multiple is not UNSET:
            field_dict["multiple"] = multiple
        if audience is not UNSET:
            field_dict["audience"] = audience
        if closes_at is not UNSET:
            field_dict["closesAt"] = closes_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        _src = dict(src_dict)
        question = _src.pop("question")

        options = cast(list[str], _src.pop("options"))

        multiple = _src.pop("multiple", UNSET)

        _audience = _src.pop("audience", UNSET)
        audience: CreateAdminPollBodyAudience | Unset
        if isinstance(_audience, Unset):
            audience = UNSET
        else:
            audience = check_create_admin_poll_body_audience(_audience)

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

        create_admin_poll_body = cls(
            question=question,
            options=options,
            multiple=multiple,
            audience=audience,
            closes_at=closes_at,
        )

        create_admin_poll_body.additional_properties = _src
        return create_admin_poll_body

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
