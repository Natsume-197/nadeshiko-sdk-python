from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.admin_email_broadcast_audience import (
    AdminEmailBroadcastAudience,
    check_admin_email_broadcast_audience,
)
from ..models.admin_email_broadcast_status import (
    AdminEmailBroadcastStatus,
    check_admin_email_broadcast_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.admin_email_broadcast_audience_params import AdminEmailBroadcastAudienceParams


T = TypeVar("T", bound="AdminEmailBroadcast")


@_attrs_define
class AdminEmailBroadcast:
    """
    Attributes:
        id (UUID):
        campaign_key (str):
        subject (str):
        body_markdown (str):
        audience (AdminEmailBroadcastAudience):
        audience_params (AdminEmailBroadcastAudienceParams):
        status (AdminEmailBroadcastStatus):
        recipient_count (int):
        sent_count (int):
        failed_count (int):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        preview_text (None | str | Unset):
        cta_label (None | str | Unset):
        cta_url (None | str | Unset):
        error (None | str | Unset):
        sent_at (datetime.datetime | None | Unset):
    """

    id: UUID
    campaign_key: str
    subject: str
    body_markdown: str
    audience: AdminEmailBroadcastAudience
    audience_params: AdminEmailBroadcastAudienceParams
    status: AdminEmailBroadcastStatus
    recipient_count: int
    sent_count: int
    failed_count: int
    created_at: datetime.datetime
    updated_at: datetime.datetime
    preview_text: None | str | Unset = UNSET
    cta_label: None | str | Unset = UNSET
    cta_url: None | str | Unset = UNSET
    error: None | str | Unset = UNSET
    sent_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        campaign_key = self.campaign_key

        subject = self.subject

        body_markdown = self.body_markdown

        audience: str = self.audience

        audience_params = self.audience_params.to_dict()

        status: str = self.status

        recipient_count = self.recipient_count

        sent_count = self.sent_count

        failed_count = self.failed_count

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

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

        error: None | str | Unset
        if isinstance(self.error, Unset):
            error = UNSET
        else:
            error = self.error

        sent_at: None | str | Unset
        if isinstance(self.sent_at, Unset):
            sent_at = UNSET
        elif isinstance(self.sent_at, datetime.datetime):
            sent_at = self.sent_at.isoformat()
        else:
            sent_at = self.sent_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "campaignKey": campaign_key,
                "subject": subject,
                "bodyMarkdown": body_markdown,
                "audience": audience,
                "audienceParams": audience_params,
                "status": status,
                "recipientCount": recipient_count,
                "sentCount": sent_count,
                "failedCount": failed_count,
                "createdAt": created_at,
                "updatedAt": updated_at,
            }
        )
        if preview_text is not UNSET:
            field_dict["previewText"] = preview_text
        if cta_label is not UNSET:
            field_dict["ctaLabel"] = cta_label
        if cta_url is not UNSET:
            field_dict["ctaUrl"] = cta_url
        if error is not UNSET:
            field_dict["error"] = error
        if sent_at is not UNSET:
            field_dict["sentAt"] = sent_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.admin_email_broadcast_audience_params import AdminEmailBroadcastAudienceParams  # noqa: PLC0415

        _src = dict(src_dict)
        id = UUID(_src.pop("id"))

        campaign_key = _src.pop("campaignKey")

        subject = _src.pop("subject")

        body_markdown = _src.pop("bodyMarkdown")

        audience = check_admin_email_broadcast_audience(_src.pop("audience"))

        audience_params = AdminEmailBroadcastAudienceParams.from_dict(_src.pop("audienceParams"))

        status = check_admin_email_broadcast_status(_src.pop("status"))

        recipient_count = _src.pop("recipientCount")

        sent_count = _src.pop("sentCount")

        failed_count = _src.pop("failedCount")

        created_at = datetime.datetime.fromisoformat(_src.pop("createdAt"))

        updated_at = datetime.datetime.fromisoformat(_src.pop("updatedAt"))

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

        def _parse_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error = _parse_error(_src.pop("error", UNSET))

        def _parse_sent_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sent_at_type_0 = datetime.datetime.fromisoformat(data)

                return sent_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        sent_at = _parse_sent_at(_src.pop("sentAt", UNSET))

        admin_email_broadcast = cls(
            id=id,
            campaign_key=campaign_key,
            subject=subject,
            body_markdown=body_markdown,
            audience=audience,
            audience_params=audience_params,
            status=status,
            recipient_count=recipient_count,
            sent_count=sent_count,
            failed_count=failed_count,
            created_at=created_at,
            updated_at=updated_at,
            preview_text=preview_text,
            cta_label=cta_label,
            cta_url=cta_url,
            error=error,
            sent_at=sent_at,
        )

        admin_email_broadcast.additional_properties = _src
        return admin_email_broadcast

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
