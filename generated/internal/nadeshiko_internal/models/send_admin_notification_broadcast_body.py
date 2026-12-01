from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.send_admin_notification_broadcast_body_audience import (
    SendAdminNotificationBroadcastBodyAudience,
    check_send_admin_notification_broadcast_body_audience,
)
from ..models.send_admin_notification_broadcast_body_kind import (
    SendAdminNotificationBroadcastBodyKind,
    check_send_admin_notification_broadcast_body_kind,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="SendAdminNotificationBroadcastBody")


@_attrs_define
class SendAdminNotificationBroadcastBody:
    """
    Attributes:
        kind (SendAdminNotificationBroadcastBodyKind):
        audience (SendAdminNotificationBroadcastBodyAudience):
        title (str):
        message (str):
        target_user_id (int | None | Unset):
        link_url (None | str | Unset):
        link_label (None | str | Unset):
    """

    kind: SendAdminNotificationBroadcastBodyKind
    audience: SendAdminNotificationBroadcastBodyAudience
    title: str
    message: str
    target_user_id: int | None | Unset = UNSET
    link_url: None | str | Unset = UNSET
    link_label: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind: str = self.kind

        audience: str = self.audience

        title = self.title

        message = self.message

        target_user_id: int | None | Unset
        if isinstance(self.target_user_id, Unset):
            target_user_id = UNSET
        else:
            target_user_id = self.target_user_id

        link_url: None | str | Unset
        if isinstance(self.link_url, Unset):
            link_url = UNSET
        else:
            link_url = self.link_url

        link_label: None | str | Unset
        if isinstance(self.link_label, Unset):
            link_label = UNSET
        else:
            link_label = self.link_label

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "audience": audience,
                "title": title,
                "message": message,
            }
        )
        if target_user_id is not UNSET:
            field_dict["targetUserId"] = target_user_id
        if link_url is not UNSET:
            field_dict["linkUrl"] = link_url
        if link_label is not UNSET:
            field_dict["linkLabel"] = link_label

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        _src = dict(src_dict)
        kind = check_send_admin_notification_broadcast_body_kind(_src.pop("kind"))

        audience = check_send_admin_notification_broadcast_body_audience(_src.pop("audience"))

        title = _src.pop("title")

        message = _src.pop("message")

        def _parse_target_user_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        target_user_id = _parse_target_user_id(_src.pop("targetUserId", UNSET))

        def _parse_link_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        link_url = _parse_link_url(_src.pop("linkUrl", UNSET))

        def _parse_link_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        link_label = _parse_link_label(_src.pop("linkLabel", UNSET))

        send_admin_notification_broadcast_body = cls(
            kind=kind,
            audience=audience,
            title=title,
            message=message,
            target_user_id=target_user_id,
            link_url=link_url,
            link_label=link_label,
        )

        send_admin_notification_broadcast_body.additional_properties = _src
        return send_admin_notification_broadcast_body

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
