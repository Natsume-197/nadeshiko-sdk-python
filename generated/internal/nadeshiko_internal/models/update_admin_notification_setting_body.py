from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_admin_notification_setting_body_params import (
        UpdateAdminNotificationSettingBodyParams,
    )


T = TypeVar("T", bound="UpdateAdminNotificationSettingBody")


@_attrs_define
class UpdateAdminNotificationSettingBody:
    """
    Attributes:
        site_enabled (bool | Unset):
        email_enabled (bool | Unset):
        params (UpdateAdminNotificationSettingBodyParams | Unset):
        subject_override (None | str | Unset):
        body_override (None | str | Unset):
        reset_params (bool | Unset):
        reset_template (bool | Unset):
    """

    site_enabled: bool | Unset = UNSET
    email_enabled: bool | Unset = UNSET
    params: UpdateAdminNotificationSettingBodyParams | Unset = UNSET
    subject_override: None | str | Unset = UNSET
    body_override: None | str | Unset = UNSET
    reset_params: bool | Unset = UNSET
    reset_template: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        site_enabled = self.site_enabled

        email_enabled = self.email_enabled

        params: dict[str, Any] | Unset = UNSET
        if not isinstance(self.params, Unset):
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

        reset_params = self.reset_params

        reset_template = self.reset_template

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if site_enabled is not UNSET:
            field_dict["siteEnabled"] = site_enabled
        if email_enabled is not UNSET:
            field_dict["emailEnabled"] = email_enabled
        if params is not UNSET:
            field_dict["params"] = params
        if subject_override is not UNSET:
            field_dict["subjectOverride"] = subject_override
        if body_override is not UNSET:
            field_dict["bodyOverride"] = body_override
        if reset_params is not UNSET:
            field_dict["resetParams"] = reset_params
        if reset_template is not UNSET:
            field_dict["resetTemplate"] = reset_template

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_admin_notification_setting_body_params import (
            UpdateAdminNotificationSettingBodyParams,  # noqa: PLC0415
        )

        _src = dict(src_dict)
        site_enabled = _src.pop("siteEnabled", UNSET)

        email_enabled = _src.pop("emailEnabled", UNSET)

        _params = _src.pop("params", UNSET)
        params: UpdateAdminNotificationSettingBodyParams | Unset
        if isinstance(_params, Unset):
            params = UNSET
        else:
            params = UpdateAdminNotificationSettingBodyParams.from_dict(_params)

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

        reset_params = _src.pop("resetParams", UNSET)

        reset_template = _src.pop("resetTemplate", UNSET)

        update_admin_notification_setting_body = cls(
            site_enabled=site_enabled,
            email_enabled=email_enabled,
            params=params,
            subject_override=subject_override,
            body_override=body_override,
            reset_params=reset_params,
            reset_template=reset_template,
        )

        update_admin_notification_setting_body.additional_properties = _src
        return update_admin_notification_setting_body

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
