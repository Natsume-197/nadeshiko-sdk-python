from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.admin_dictionaries_overview_problems_item_status import (
    AdminDictionariesOverviewProblemsItemStatus,
    check_admin_dictionaries_overview_problems_item_status,
)

if TYPE_CHECKING:
    from ..models.admin_dictionaries_overview_problems_item_accounts_item import (
        AdminDictionariesOverviewProblemsItemAccountsItem,
    )


T = TypeVar("T", bound="AdminDictionariesOverviewProblemsItem")


@_attrs_define
class AdminDictionariesOverviewProblemsItem:
    """
    Attributes:
        id (int):
        title (str):
        revision (str):
        status (AdminDictionariesOverviewProblemsItemStatus):
        error_message (None | str):
        zip_bytes (int):
        created_at (datetime.datetime):
        import_started_at (datetime.datetime | None):
        accounts (list[AdminDictionariesOverviewProblemsItemAccountsItem]):
    """

    id: int
    title: str
    revision: str
    status: AdminDictionariesOverviewProblemsItemStatus
    error_message: None | str
    zip_bytes: int
    created_at: datetime.datetime
    import_started_at: datetime.datetime | None
    accounts: list[AdminDictionariesOverviewProblemsItemAccountsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        title = self.title

        revision = self.revision

        status: str = self.status

        error_message: None | str
        error_message = self.error_message

        zip_bytes = self.zip_bytes

        created_at = self.created_at.isoformat()

        import_started_at: None | str
        if isinstance(self.import_started_at, datetime.datetime):
            import_started_at = self.import_started_at.isoformat()
        else:
            import_started_at = self.import_started_at

        accounts = []
        for accounts_item_data in self.accounts:
            accounts_item = accounts_item_data.to_dict()
            accounts.append(accounts_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "title": title,
                "revision": revision,
                "status": status,
                "errorMessage": error_message,
                "zipBytes": zip_bytes,
                "createdAt": created_at,
                "importStartedAt": import_started_at,
                "accounts": accounts,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.admin_dictionaries_overview_problems_item_accounts_item import (
            AdminDictionariesOverviewProblemsItemAccountsItem,  # noqa: PLC0415
        )

        _src = dict(src_dict)
        id = _src.pop("id")

        title = _src.pop("title")

        revision = _src.pop("revision")

        status = check_admin_dictionaries_overview_problems_item_status(_src.pop("status"))

        def _parse_error_message(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        error_message = _parse_error_message(_src.pop("errorMessage"))

        zip_bytes = _src.pop("zipBytes")

        created_at = datetime.datetime.fromisoformat(_src.pop("createdAt"))

        def _parse_import_started_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                import_started_at_type_0 = datetime.datetime.fromisoformat(data)

                return import_started_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        import_started_at = _parse_import_started_at(_src.pop("importStartedAt"))

        accounts = []
        _accounts = _src.pop("accounts")
        for accounts_item_data in _accounts:
            accounts_item = AdminDictionariesOverviewProblemsItemAccountsItem.from_dict(
                accounts_item_data
            )

            accounts.append(accounts_item)

        admin_dictionaries_overview_problems_item = cls(
            id=id,
            title=title,
            revision=revision,
            status=status,
            error_message=error_message,
            zip_bytes=zip_bytes,
            created_at=created_at,
            import_started_at=import_started_at,
            accounts=accounts,
        )

        admin_dictionaries_overview_problems_item.additional_properties = _src
        return admin_dictionaries_overview_problems_item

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
