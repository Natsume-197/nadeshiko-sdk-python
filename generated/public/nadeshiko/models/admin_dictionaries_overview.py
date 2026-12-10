from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.admin_dictionaries_overview_artifacts import AdminDictionariesOverviewArtifacts
    from ..models.admin_dictionaries_overview_problems_item import (
        AdminDictionariesOverviewProblemsItem,
    )
    from ..models.admin_dictionaries_overview_top_accounts_item import (
        AdminDictionariesOverviewTopAccountsItem,
    )


T = TypeVar("T", bound="AdminDictionariesOverview")


@_attrs_define
class AdminDictionariesOverview:
    """
    Attributes:
        enabled (bool): Whether custom dictionaries are switched on
        artifacts (AdminDictionariesOverviewArtifacts):
        links (int): Account-to-dictionary links
        accounts (int): Accounts with at least one dictionary
        pending_uploads (int): Upload reservations not yet completed and not expired
        problems (list[AdminDictionariesOverviewProblemsItem]): Failed imports, and imports with no progress for over 30
            minutes
        top_accounts (list[AdminDictionariesOverviewTopAccountsItem]): Accounts by indexed space used, largest first (at
            most 15)
    """

    enabled: bool
    artifacts: AdminDictionariesOverviewArtifacts
    links: int
    accounts: int
    pending_uploads: int
    problems: list[AdminDictionariesOverviewProblemsItem]
    top_accounts: list[AdminDictionariesOverviewTopAccountsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        artifacts = self.artifacts.to_dict()

        links = self.links

        accounts = self.accounts

        pending_uploads = self.pending_uploads

        problems = []
        for problems_item_data in self.problems:
            problems_item = problems_item_data.to_dict()
            problems.append(problems_item)

        top_accounts = []
        for top_accounts_item_data in self.top_accounts:
            top_accounts_item = top_accounts_item_data.to_dict()
            top_accounts.append(top_accounts_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "enabled": enabled,
                "artifacts": artifacts,
                "links": links,
                "accounts": accounts,
                "pendingUploads": pending_uploads,
                "problems": problems,
                "topAccounts": top_accounts,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.admin_dictionaries_overview_artifacts import (
            AdminDictionariesOverviewArtifacts,  # noqa: PLC0415
        )
        from ..models.admin_dictionaries_overview_problems_item import (
            AdminDictionariesOverviewProblemsItem,  # noqa: PLC0415
        )
        from ..models.admin_dictionaries_overview_top_accounts_item import (
            AdminDictionariesOverviewTopAccountsItem,  # noqa: PLC0415
        )

        _src = dict(src_dict)
        enabled = _src.pop("enabled")

        artifacts = AdminDictionariesOverviewArtifacts.from_dict(_src.pop("artifacts"))

        links = _src.pop("links")

        accounts = _src.pop("accounts")

        pending_uploads = _src.pop("pendingUploads")

        problems = []
        _problems = _src.pop("problems")
        for problems_item_data in _problems:
            problems_item = AdminDictionariesOverviewProblemsItem.from_dict(problems_item_data)

            problems.append(problems_item)

        top_accounts = []
        _top_accounts = _src.pop("topAccounts")
        for top_accounts_item_data in _top_accounts:
            top_accounts_item = AdminDictionariesOverviewTopAccountsItem.from_dict(
                top_accounts_item_data
            )

            top_accounts.append(top_accounts_item)

        admin_dictionaries_overview = cls(
            enabled=enabled,
            artifacts=artifacts,
            links=links,
            accounts=accounts,
            pending_uploads=pending_uploads,
            problems=problems,
            top_accounts=top_accounts,
        )

        admin_dictionaries_overview.additional_properties = _src
        return admin_dictionaries_overview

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
