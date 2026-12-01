from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_admin_notification_setting_response_200_params import (
        UpdateAdminNotificationSettingResponse200Params,
    )


T = TypeVar("T", bound="UpdateAdminNotificationSettingResponse200")


@_attrs_define
class UpdateAdminNotificationSettingResponse200:
    """
    Attributes:
        kind (str):
        site_enabled (bool):
        email_enabled (bool):
        params (UpdateAdminNotificationSettingResponse200Params):
        subject_override (None | str | Unset):
        body_override (None | str | Unset):
        updated_at (datetime.datetime | None | Unset):
    """

    kind: str
    site_enabled: bool
    email_enabled: bool
    params: UpdateAdminNotificationSettingResponse200Params
    subject_override: None | str | Unset = UNSET
    body_override: None | str | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        site_enabled = self.site_enabled

        email_enabled = self.email_enabled

        params = self.params.to_dict()

        subject_override: None | str | Unset
        if isinstance(self.subject_override, Unset):
            subject_override = UNSET
        else:
            subject_override = self.subject_override

        body_override: None | str | Unset
        if isinstance(self.body_override, Unset):
            body_override = UNSET
        else:
            body_override = self.body_override

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "siteEnabled": site_enabled,
                "emailEnabled": email_enabled,
                "params": params,
            }
        )
        if subject_override is not UNSET:
            field_dict["subjectOverride"] = subject_override
        if body_override is not UNSET:
            field_dict["bodyOverride"] = body_override
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_admin_notification_setting_response_200_params import (
            UpdateAdminNotificationSettingResponse200Params,  # noqa: PLC0415
        )

        _src = dict(src_dict)
        kind = _src.pop("kind")

        site_enabled = _src.pop("siteEnabled")

        email_enabled = _src.pop("emailEnabled")

        params = UpdateAdminNotificationSettingResponse200Params.from_dict(_src.pop("params"))

        def _parse_subject_override(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        subject_override = _parse_subject_override(_src.pop("subjectOverride", UNSET))

        def _parse_body_override(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        body_override = _parse_body_override(_src.pop("bodyOverride", UNSET))

        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(_src.pop("updatedAt", UNSET))

        update_admin_notification_setting_response_200 = cls(
            kind=kind,
            site_enabled=site_enabled,
            email_enabled=email_enabled,
            params=params,
            subject_override=subject_override,
            body_override=body_override,
            updated_at=updated_at,
        )

        update_admin_notification_setting_response_200.additional_properties = _src
        return update_admin_notification_setting_response_200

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
