from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AdminFeedback")


@_attrs_define
class AdminFeedback:
    """
    Attributes:
        id (int):  Example: 18.
        body (str): The message as sent
        email (None | str): Reply address; the account's for signed-in senders
        user_id (int | None):
        username (None | str): Account name when the sender was signed in and the account still exists
        page_path (None | str): Path and query of the page the feedback was sent from
        locale (None | str):
        country (None | str):
        user_agent (None | str):
        app_version (None | str):
        replay_url (None | str): PostHog session replay, when the sender had a recorded session
        created_at (datetime.datetime):
        handled_at (datetime.datetime | None):
    """

    id: int
    body: str
    email: None | str
    user_id: int | None
    username: None | str
    page_path: None | str
    locale: None | str
    country: None | str
    user_agent: None | str
    app_version: None | str
    replay_url: None | str
    created_at: datetime.datetime
    handled_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        body = self.body

        email: None | str
        email = self.email

        user_id: int | None
        user_id = self.user_id

        username: None | str
        username = self.username

        page_path: None | str
        page_path = self.page_path

        locale: None | str
        locale = self.locale

        country: None | str
        country = self.country

        user_agent: None | str
        user_agent = self.user_agent

        app_version: None | str
        app_version = self.app_version

        replay_url: None | str
        replay_url = self.replay_url

        created_at = self.created_at.isoformat()

        handled_at: None | str
        if isinstance(self.handled_at, datetime.datetime):
            handled_at = self.handled_at.isoformat()
        else:
            handled_at = self.handled_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "body": body,
                "email": email,
                "userId": user_id,
                "username": username,
                "pagePath": page_path,
                "locale": locale,
                "country": country,
                "userAgent": user_agent,
                "appVersion": app_version,
                "replayUrl": replay_url,
                "createdAt": created_at,
                "handledAt": handled_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        _src = dict(src_dict)
        id = _src.pop("id")

        body = _src.pop("body")

        def _parse_email(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        email = _parse_email(_src.pop("email"))

        def _parse_user_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        user_id = _parse_user_id(_src.pop("userId"))

        def _parse_username(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        username = _parse_username(_src.pop("username"))

        def _parse_page_path(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        page_path = _parse_page_path(_src.pop("pagePath"))

        def _parse_locale(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        locale = _parse_locale(_src.pop("locale"))

        def _parse_country(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        country = _parse_country(_src.pop("country"))

        def _parse_user_agent(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        user_agent = _parse_user_agent(_src.pop("userAgent"))

        def _parse_app_version(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        app_version = _parse_app_version(_src.pop("appVersion"))

        def _parse_replay_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        replay_url = _parse_replay_url(_src.pop("replayUrl"))

        created_at = datetime.datetime.fromisoformat(_src.pop("createdAt"))

        def _parse_handled_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                handled_at_type_0 = datetime.datetime.fromisoformat(data)

                return handled_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        handled_at = _parse_handled_at(_src.pop("handledAt"))

        admin_feedback = cls(
            id=id,
            body=body,
            email=email,
            user_id=user_id,
            username=username,
            page_path=page_path,
            locale=locale,
            country=country,
            user_agent=user_agent,
            app_version=app_version,
            replay_url=replay_url,
            created_at=created_at,
            handled_at=handled_at,
        )

        admin_feedback.additional_properties = _src
        return admin_feedback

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
