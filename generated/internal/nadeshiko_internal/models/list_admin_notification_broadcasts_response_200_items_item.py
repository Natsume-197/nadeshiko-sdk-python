from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.list_admin_notification_broadcasts_response_200_items_item_audience import (
    ListAdminNotificationBroadcastsResponse200ItemsItemAudience,
    check_list_admin_notification_broadcasts_response_200_items_item_audience,
)
from ..models.list_admin_notification_broadcasts_response_200_items_item_kind import (
    ListAdminNotificationBroadcastsResponse200ItemsItemKind,
    check_list_admin_notification_broadcasts_response_200_items_item_kind,
)
from ..models.list_admin_notification_broadcasts_response_200_items_item_status import (
    ListAdminNotificationBroadcastsResponse200ItemsItemStatus,
    check_list_admin_notification_broadcasts_response_200_items_item_status,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ListAdminNotificationBroadcastsResponse200ItemsItem")


@_attrs_define
class ListAdminNotificationBroadcastsResponse200ItemsItem:
    """
    Attributes:
        id (UUID):
        kind (ListAdminNotificationBroadcastsResponse200ItemsItemKind):
        audience (ListAdminNotificationBroadcastsResponse200ItemsItemAudience):
        title (str):
        message (str):
        status (ListAdminNotificationBroadcastsResponse200ItemsItemStatus):
        recipient_count (int):
        sent_count (int):
        created_at (datetime.datetime):
        target_user_id (int | None | Unset):
        target_username (None | str | Unset):
        link_url (None | str | Unset):
        link_label (None | str | Unset):
        error (None | str | Unset):
        sent_at (datetime.datetime | None | Unset):
    """

    id: UUID
    kind: ListAdminNotificationBroadcastsResponse200ItemsItemKind
    audience: ListAdminNotificationBroadcastsResponse200ItemsItemAudience
    title: str
    message: str
    status: ListAdminNotificationBroadcastsResponse200ItemsItemStatus
    recipient_count: int
    sent_count: int
    created_at: datetime.datetime
    target_user_id: int | None | Unset = UNSET
    target_username: None | str | Unset = UNSET
    link_url: None | str | Unset = UNSET
    link_label: None | str | Unset = UNSET
    error: None | str | Unset = UNSET
    sent_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        kind: str = self.kind

        audience: str = self.audience

        title = self.title

        message = self.message

        status: str = self.status

        recipient_count = self.recipient_count

        sent_count = self.sent_count

        created_at = self.created_at.isoformat()

        target_user_id: int | None | Unset
        if isinstance(self.target_user_id, Unset):
            target_user_id = UNSET
        else:
            target_user_id = self.target_user_id

        target_username: None | str | Unset
        if isinstance(self.target_username, Unset):
            target_username = UNSET
        else:
            target_username = self.target_username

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
                "kind": kind,
                "audience": audience,
                "title": title,
                "message": message,
                "status": status,
                "recipientCount": recipient_count,
                "sentCount": sent_count,
                "createdAt": created_at,
            }
        )
        if target_user_id is not UNSET:
            field_dict["targetUserId"] = target_user_id
        if target_username is not UNSET:
            field_dict["targetUsername"] = target_username
        if link_url is not UNSET:
            field_dict["linkUrl"] = link_url
        if link_label is not UNSET:
            field_dict["linkLabel"] = link_label
        if error is not UNSET:
            field_dict["error"] = error
        if sent_at is not UNSET:
            field_dict["sentAt"] = sent_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        _src = dict(src_dict)
        id = UUID(_src.pop("id"))

        kind = check_list_admin_notification_broadcasts_response_200_items_item_kind(
            _src.pop("kind")
        )

        audience = check_list_admin_notification_broadcasts_response_200_items_item_audience(
            _src.pop("audience")
        )

        title = _src.pop("title")

        message = _src.pop("message")

        status = check_list_admin_notification_broadcasts_response_200_items_item_status(
            _src.pop("status")
        )

        recipient_count = _src.pop("recipientCount")

        sent_count = _src.pop("sentCount")

        created_at = datetime.datetime.fromisoformat(_src.pop("createdAt"))

        def _parse_target_user_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        target_user_id = _parse_target_user_id(_src.pop("targetUserId", UNSET))

        def _parse_target_username(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        target_username = _parse_target_username(_src.pop("targetUsername", UNSET))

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

        list_admin_notification_broadcasts_response_200_items_item = cls(
            id=id,
            kind=kind,
            audience=audience,
            title=title,
            message=message,
            status=status,
            recipient_count=recipient_count,
            sent_count=sent_count,
            created_at=created_at,
            target_user_id=target_user_id,
            target_username=target_username,
            link_url=link_url,
            link_label=link_label,
            error=error,
            sent_at=sent_at,
        )

        list_admin_notification_broadcasts_response_200_items_item.additional_properties = _src
        return list_admin_notification_broadcasts_response_200_items_item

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
