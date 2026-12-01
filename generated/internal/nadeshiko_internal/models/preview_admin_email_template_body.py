from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PreviewAdminEmailTemplateBody")


@_attrs_define
class PreviewAdminEmailTemplateBody:
    """
    Attributes:
        subject_override (None | str | Unset):
        body_override (None | str | Unset):
        preview_text (None | str | Unset):
        cta_label (None | str | Unset):
        cta_url (None | str | Unset):
        send_test_to (None | str | Unset):
    """

    subject_override: None | str | Unset = UNSET
    body_override: None | str | Unset = UNSET
    preview_text: None | str | Unset = UNSET
    cta_label: None | str | Unset = UNSET
    cta_url: None | str | Unset = UNSET
    send_test_to: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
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

        preview_text: None | str | Unset
        if isinstance(self.preview_text, Unset):
            preview_text = UNSET
        else:
            preview_text = self.preview_text

        cta_label: None | str | Unset
        if isinstance(self.cta_label, Unset):
            cta_label = UNSET
        else:
            cta_label = self.cta_label

        cta_url: None | str | Unset
        if isinstance(self.cta_url, Unset):
            cta_url = UNSET
        else:
            cta_url = self.cta_url

        send_test_to: None | str | Unset
        if isinstance(self.send_test_to, Unset):
            send_test_to = UNSET
        else:
            send_test_to = self.send_test_to

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if subject_override is not UNSET:
            field_dict["subjectOverride"] = subject_override
        if body_override is not UNSET:
            field_dict["bodyOverride"] = body_override
        if preview_text is not UNSET:
            field_dict["previewText"] = preview_text
        if cta_label is not UNSET:
            field_dict["ctaLabel"] = cta_label
        if cta_url is not UNSET:
            field_dict["ctaUrl"] = cta_url
        if send_test_to is not UNSET:
            field_dict["sendTestTo"] = send_test_to

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        _src = dict(src_dict)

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

        def _parse_preview_text(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        preview_text = _parse_preview_text(_src.pop("previewText", UNSET))

        def _parse_cta_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cta_label = _parse_cta_label(_src.pop("ctaLabel", UNSET))

        def _parse_cta_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cta_url = _parse_cta_url(_src.pop("ctaUrl", UNSET))

        def _parse_send_test_to(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        send_test_to = _parse_send_test_to(_src.pop("sendTestTo", UNSET))

        preview_admin_email_template_body = cls(
            subject_override=subject_override,
            body_override=body_override,
            preview_text=preview_text,
            cta_label=cta_label,
            cta_url=cta_url,
            send_test_to=send_test_to,
        )

        preview_admin_email_template_body.additional_properties = _src
        return preview_admin_email_template_body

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
