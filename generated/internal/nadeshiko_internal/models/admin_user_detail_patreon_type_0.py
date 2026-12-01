from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AdminUserDetailPatreonType0")


@_attrs_define
class AdminUserDetailPatreonType0:
    """The linked Patreon membership, or null when none is linked

    Attributes:
        patron_status (None | str):
        entitled_amount_cents (int):
        entitled_tier_ids (list[str]):
        membership_checked_at (datetime.datetime):
    """

    patron_status: None | str
    entitled_amount_cents: int
    entitled_tier_ids: list[str]
    membership_checked_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        patron_status: None | str
        patron_status = self.patron_status

        entitled_amount_cents = self.entitled_amount_cents

        entitled_tier_ids = self.entitled_tier_ids

        membership_checked_at = self.membership_checked_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "patronStatus": patron_status,
                "entitledAmountCents": entitled_amount_cents,
                "entitledTierIds": entitled_tier_ids,
                "membershipCheckedAt": membership_checked_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        _src = dict(src_dict)

        def _parse_patron_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        patron_status = _parse_patron_status(_src.pop("patronStatus"))

        entitled_amount_cents = _src.pop("entitledAmountCents")

        entitled_tier_ids = cast(list[str], _src.pop("entitledTierIds"))

        membership_checked_at = datetime.datetime.fromisoformat(_src.pop("membershipCheckedAt"))

        admin_user_detail_patreon_type_0 = cls(
            patron_status=patron_status,
            entitled_amount_cents=entitled_amount_cents,
            entitled_tier_ids=entitled_tier_ids,
            membership_checked_at=membership_checked_at,
        )

        admin_user_detail_patreon_type_0.additional_properties = _src
        return admin_user_detail_patreon_type_0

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
