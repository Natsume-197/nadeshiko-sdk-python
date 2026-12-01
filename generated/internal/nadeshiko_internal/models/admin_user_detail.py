from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.account_quota_state import AccountQuotaState
    from ..models.admin_user_detail_counts import AdminUserDetailCounts
    from ..models.admin_user_detail_patreon_type_0 import AdminUserDetailPatreonType0
    from ..models.admin_user_detail_trackers_item import AdminUserDetailTrackersItem
    from ..models.admin_user_session import AdminUserSession
    from ..models.admin_user_with_providers import AdminUserWithProviders


T = TypeVar("T", bound="AdminUserDetail")


@_attrs_define
class AdminUserDetail:
    """
    Attributes:
        user (AdminUserWithProviders):
        signup_country (None | str):
        last_seen_country (None | str):
        quota (AccountQuotaState):
        patreon (AdminUserDetailPatreonType0 | None): The linked Patreon membership, or null when none is linked
        trackers (list[AdminUserDetailTrackersItem]): Linked anime trackers
        sessions (list[AdminUserSession]): Unexpired sessions, newest first
        counts (AdminUserDetailCounts):
    """

    user: AdminUserWithProviders
    signup_country: None | str
    last_seen_country: None | str
    quota: AccountQuotaState
    patreon: AdminUserDetailPatreonType0 | None
    trackers: list[AdminUserDetailTrackersItem]
    sessions: list[AdminUserSession]
    counts: AdminUserDetailCounts
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.admin_user_detail_patreon_type_0 import AdminUserDetailPatreonType0  # noqa: PLC0415

        user = self.user.to_dict()

        signup_country: None | str
        signup_country = self.signup_country

        last_seen_country: None | str
        last_seen_country = self.last_seen_country

        quota = self.quota.to_dict()

        patreon: dict[str, Any] | None
        if isinstance(self.patreon, AdminUserDetailPatreonType0):
            patreon = self.patreon.to_dict()
        else:
            patreon = self.patreon

        trackers = []
        for trackers_item_data in self.trackers:
            trackers_item = trackers_item_data.to_dict()
            trackers.append(trackers_item)

        sessions = []
        for sessions_item_data in self.sessions:
            sessions_item = sessions_item_data.to_dict()
            sessions.append(sessions_item)

        counts = self.counts.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "user": user,
                "signupCountry": signup_country,
                "lastSeenCountry": last_seen_country,
                "quota": quota,
                "patreon": patreon,
                "trackers": trackers,
                "sessions": sessions,
                "counts": counts,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_quota_state import AccountQuotaState  # noqa: PLC0415
        from ..models.admin_user_detail_counts import AdminUserDetailCounts  # noqa: PLC0415
        from ..models.admin_user_detail_patreon_type_0 import AdminUserDetailPatreonType0  # noqa: PLC0415
        from ..models.admin_user_detail_trackers_item import AdminUserDetailTrackersItem  # noqa: PLC0415
        from ..models.admin_user_session import AdminUserSession  # noqa: PLC0415
        from ..models.admin_user_with_providers import AdminUserWithProviders  # noqa: PLC0415

        _src = dict(src_dict)
        user = AdminUserWithProviders.from_dict(_src.pop("user"))

        def _parse_signup_country(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        signup_country = _parse_signup_country(_src.pop("signupCountry"))

        def _parse_last_seen_country(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        last_seen_country = _parse_last_seen_country(_src.pop("lastSeenCountry"))

        quota = AccountQuotaState.from_dict(_src.pop("quota"))

        def _parse_patreon(data: object) -> AdminUserDetailPatreonType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                patreon_type_0 = AdminUserDetailPatreonType0.from_dict(data)

                return patreon_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AdminUserDetailPatreonType0 | None, data)

        patreon = _parse_patreon(_src.pop("patreon"))

        trackers = []
        _trackers = _src.pop("trackers")
        for trackers_item_data in _trackers:
            trackers_item = AdminUserDetailTrackersItem.from_dict(trackers_item_data)

            trackers.append(trackers_item)

        sessions = []
        _sessions = _src.pop("sessions")
        for sessions_item_data in _sessions:
            sessions_item = AdminUserSession.from_dict(sessions_item_data)

            sessions.append(sessions_item)

        counts = AdminUserDetailCounts.from_dict(_src.pop("counts"))

        admin_user_detail = cls(
            user=user,
            signup_country=signup_country,
            last_seen_country=last_seen_country,
            quota=quota,
            patreon=patreon,
            trackers=trackers,
            sessions=sessions,
            counts=counts,
        )

        admin_user_detail.additional_properties = _src
        return admin_user_detail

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
