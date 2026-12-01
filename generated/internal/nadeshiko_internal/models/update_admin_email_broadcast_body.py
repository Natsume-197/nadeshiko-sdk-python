from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.update_admin_email_broadcast_body_audience import (
    UpdateAdminEmailBroadcastBodyAudience,
    check_update_admin_email_broadcast_body_audience,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_admin_email_broadcast_body_audience_params import (
        UpdateAdminEmailBroadcastBodyAudienceParams,
    )


T = TypeVar("T", bound="UpdateAdminEmailBroadcastBody")


@_attrs_define
class UpdateAdminEmailBroadcastBody:
    """
    Attributes:
        campaign_key (str | Unset):
        subject (str | Unset):
        preview_text (None | str | Unset):
        body_markdown (str | Unset):
        cta_label (None | str | Unset):
        cta_url (None | str | Unset):
        audience (UpdateAdminEmailBroadcastBodyAudience | Unset):
        audience_params (UpdateAdminEmailBroadcastBodyAudienceParams | Unset):
    """

    campaign_key: str | Unset = UNSET
    subject: str | Unset = UNSET
    preview_text: None | str | Unset = UNSET
    body_markdown: str | Unset = UNSET
    cta_label: None | str | Unset = UNSET
    cta_url: None | str | Unset = UNSET
    audience: UpdateAdminEmailBroadcastBodyAudience | Unset = UNSET
    audience_params: UpdateAdminEmailBroadcastBodyAudienceParams | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        campaign_key = self.campaign_key

        subject = self.subject

        preview_text: None | str | Unset
        if isinstance(self.preview_text, Unset):
            preview_text = UNSET
        else:
            preview_text = self.preview_text

        body_markdown = self.body_markdown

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

        audience: str | Unset = UNSET
        if not isinstance(self.audience, Unset):
            audience = self.audience

        audience_params: dict[str, Any] | Unset = UNSET
        if not isinstance(self.audience_params, Unset):
            audience_params = self.audience_params.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if campaign_key is not UNSET:
            field_dict["campaignKey"] = campaign_key
        if subject is not UNSET:
            field_dict["subject"] = subject
        if preview_text is not UNSET:
            field_dict["previewText"] = preview_text
        if body_markdown is not UNSET:
            field_dict["bodyMarkdown"] = body_markdown
        if cta_label is not UNSET:
            field_dict["ctaLabel"] = cta_label
        if cta_url is not UNSET:
            field_dict["ctaUrl"] = cta_url
        if audience is not UNSET:
            field_dict["audience"] = audience
        if audience_params is not UNSET:
            field_dict["audienceParams"] = audience_params

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_admin_email_broadcast_body_audience_params import (
            UpdateAdminEmailBroadcastBodyAudienceParams,  # noqa: PLC0415
        )

        _src = dict(src_dict)
        campaign_key = _src.pop("campaignKey", UNSET)

        subject = _src.pop("subject", UNSET)

        def _parse_preview_text(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        preview_text = _parse_preview_text(_src.pop("previewText", UNSET))

        body_markdown = _src.pop("bodyMarkdown", UNSET)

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

        _audience = _src.pop("audience", UNSET)
        audience: UpdateAdminEmailBroadcastBodyAudience | Unset
        if isinstance(_audience, Unset):
            audience = UNSET
        else:
            audience = check_update_admin_email_broadcast_body_audience(_audience)

        _audience_params = _src.pop("audienceParams", UNSET)
        audience_params: UpdateAdminEmailBroadcastBodyAudienceParams | Unset
        if isinstance(_audience_params, Unset):
            audience_params = UNSET
        else:
            audience_params = UpdateAdminEmailBroadcastBodyAudienceParams.from_dict(
                _audience_params
            )

        update_admin_email_broadcast_body = cls(
            campaign_key=campaign_key,
            subject=subject,
            preview_text=preview_text,
            body_markdown=body_markdown,
            cta_label=cta_label,
            cta_url=cta_url,
            audience=audience,
            audience_params=audience_params,
        )

        update_admin_email_broadcast_body.additional_properties = _src
        return update_admin_email_broadcast_body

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
