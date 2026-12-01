from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.admin_audit_entry_details import AdminAuditEntryDetails


T = TypeVar("T", bound="AdminAuditEntry")


@_attrs_define
class AdminAuditEntry:
    """
    Attributes:
        id (int):
        action (str):  Example: user.role.
        actor_id (int | None):
        actor_name (None | str):
        target_user_id (int | None):
        target_label (None | str): The account's email when the action happened
        target_exists (bool): Whether the target account still exists
        details (AdminAuditEntryDetails): Action-specific values (before and after, reason, counts)
        created_at (datetime.datetime):
    """

    id: int
    action: str
    actor_id: int | None
    actor_name: None | str
    target_user_id: int | None
    target_label: None | str
    target_exists: bool
    details: AdminAuditEntryDetails
    created_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        action = self.action

        actor_id: int | None
        actor_id = self.actor_id

        actor_name: None | str
        actor_name = self.actor_name

        target_user_id: int | None
        target_user_id = self.target_user_id

        target_label: None | str
        target_label = self.target_label

        target_exists = self.target_exists

        details = self.details.to_dict()

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "action": action,
                "actorId": actor_id,
                "actorName": actor_name,
                "targetUserId": target_user_id,
                "targetLabel": target_label,
                "targetExists": target_exists,
                "details": details,
                "createdAt": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.admin_audit_entry_details import AdminAuditEntryDetails  # noqa: PLC0415

        _src = dict(src_dict)
        id = _src.pop("id")

        action = _src.pop("action")

        def _parse_actor_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        actor_id = _parse_actor_id(_src.pop("actorId"))

        def _parse_actor_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        actor_name = _parse_actor_name(_src.pop("actorName"))

        def _parse_target_user_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        target_user_id = _parse_target_user_id(_src.pop("targetUserId"))

        def _parse_target_label(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        target_label = _parse_target_label(_src.pop("targetLabel"))

        target_exists = _src.pop("targetExists")

        details = AdminAuditEntryDetails.from_dict(_src.pop("details"))

        created_at = datetime.datetime.fromisoformat(_src.pop("createdAt"))

        admin_audit_entry = cls(
            id=id,
            action=action,
            actor_id=actor_id,
            actor_name=actor_name,
            target_user_id=target_user_id,
            target_label=target_label,
            target_exists=target_exists,
            details=details,
            created_at=created_at,
        )

        admin_audit_entry.additional_properties = _src
        return admin_audit_entry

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
