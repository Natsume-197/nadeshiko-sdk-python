from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.admin_user_with_providers_role import (
    AdminUserWithProvidersRole,
    check_admin_user_with_providers_role,
)

T = TypeVar("T", bound="AdminUserWithProviders")


@_attrs_define
class AdminUserWithProviders:
    """
    Attributes:
        id (int): Internal user ID. Example: 42.
        name (str): The user's display name. Example: tanaka_san.
        email (str): The user's email address. Example: tanaka@example.com.
        role (AdminUserWithProvidersRole): The user's account tier or role. Example: USER.
        email_verified (bool): Whether the account's email address has been verified.
        banned (bool): Whether the account is currently banned.
        ban_reason (None | str): Reason recorded when the account was banned, if any.
        ban_expires (datetime.datetime | None): When a temporary ban ends; null for a permanent ban or no ban.
        last_seen_at (datetime.datetime | None): Last time the account was seen on the site.
        quota_override (int | None): Per-account API quota override, when set.
        is_patron (bool): Whether a linked Patreon membership is active and paying.
        created_at (datetime.datetime): When the account was created. Example: 2024-03-15T10:00:00.000Z.
        updated_at (datetime.datetime): When the account was last modified. Example: 2024-03-15T10:00:00.000Z.
        providers (list[str]): Linked authentication providers (empty when the account has none).
    """

    id: int
    name: str
    email: str
    role: AdminUserWithProvidersRole
    email_verified: bool
    banned: bool
    ban_reason: None | str
    ban_expires: datetime.datetime | None
    last_seen_at: datetime.datetime | None
    quota_override: int | None
    is_patron: bool
    created_at: datetime.datetime
    updated_at: datetime.datetime
    providers: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        email = self.email

        role: str = self.role

        email_verified = self.email_verified

        banned = self.banned

        ban_reason: None | str
        ban_reason = self.ban_reason

        ban_expires: None | str
        if isinstance(self.ban_expires, datetime.datetime):
            ban_expires = self.ban_expires.isoformat()
        else:
            ban_expires = self.ban_expires

        last_seen_at: None | str
        if isinstance(self.last_seen_at, datetime.datetime):
            last_seen_at = self.last_seen_at.isoformat()
        else:
            last_seen_at = self.last_seen_at

        quota_override: int | None
        quota_override = self.quota_override

        is_patron = self.is_patron

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        providers = self.providers

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "email": email,
                "role": role,
                "emailVerified": email_verified,
                "banned": banned,
                "banReason": ban_reason,
                "banExpires": ban_expires,
                "lastSeenAt": last_seen_at,
                "quotaOverride": quota_override,
                "isPatron": is_patron,
                "createdAt": created_at,
                "updatedAt": updated_at,
                "providers": providers,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        _src = dict(src_dict)
        id = _src.pop("id")

        name = _src.pop("name")

        email = _src.pop("email")

        role = check_admin_user_with_providers_role(_src.pop("role"))

        email_verified = _src.pop("emailVerified")

        banned = _src.pop("banned")

        def _parse_ban_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        ban_reason = _parse_ban_reason(_src.pop("banReason"))

        def _parse_ban_expires(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ban_expires_type_0 = datetime.datetime.fromisoformat(data)

                return ban_expires_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        ban_expires = _parse_ban_expires(_src.pop("banExpires"))

        def _parse_last_seen_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_seen_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_seen_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_seen_at = _parse_last_seen_at(_src.pop("lastSeenAt"))

        def _parse_quota_override(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        quota_override = _parse_quota_override(_src.pop("quotaOverride"))

        is_patron = _src.pop("isPatron")

        created_at = datetime.datetime.fromisoformat(_src.pop("createdAt"))

        updated_at = datetime.datetime.fromisoformat(_src.pop("updatedAt"))

        providers = cast(list[str], _src.pop("providers"))

        admin_user_with_providers = cls(
            id=id,
            name=name,
            email=email,
            role=role,
            email_verified=email_verified,
            banned=banned,
            ban_reason=ban_reason,
            ban_expires=ban_expires,
            last_seen_at=last_seen_at,
            quota_override=quota_override,
            is_patron=is_patron,
            created_at=created_at,
            updated_at=updated_at,
            providers=providers,
        )

        admin_user_with_providers.additional_properties = _src
        return admin_user_with_providers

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
