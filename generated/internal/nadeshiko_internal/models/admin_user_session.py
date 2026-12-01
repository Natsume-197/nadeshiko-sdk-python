from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AdminUserSession")


@_attrs_define
class AdminUserSession:
    """
    Attributes:
        id (str): Session id
        created_at (datetime.datetime):
        updated_at (datetime.datetime): Last time the session was renewed
        expires_at (datetime.datetime):
        user_agent (None | str):
        country (None | str): ISO country code seen when the session was created
        impersonated (bool): Whether an admin opened this session by impersonation
    """

    id: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    expires_at: datetime.datetime
    user_agent: None | str
    country: None | str
    impersonated: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        expires_at = self.expires_at.isoformat()

        user_agent: None | str
        user_agent = self.user_agent

        country: None | str
        country = self.country

        impersonated = self.impersonated

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "createdAt": created_at,
                "updatedAt": updated_at,
                "expiresAt": expires_at,
                "userAgent": user_agent,
                "country": country,
                "impersonated": impersonated,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        _src = dict(src_dict)
        id = _src.pop("id")

        created_at = datetime.datetime.fromisoformat(_src.pop("createdAt"))

        updated_at = datetime.datetime.fromisoformat(_src.pop("updatedAt"))

        expires_at = datetime.datetime.fromisoformat(_src.pop("expiresAt"))

        def _parse_user_agent(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        user_agent = _parse_user_agent(_src.pop("userAgent"))

        def _parse_country(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        country = _parse_country(_src.pop("country"))

        impersonated = _src.pop("impersonated")

        admin_user_session = cls(
            id=id,
            created_at=created_at,
            updated_at=updated_at,
            expires_at=expires_at,
            user_agent=user_agent,
            country=country,
            impersonated=impersonated,
        )

        admin_user_session.additional_properties = _src
        return admin_user_session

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
