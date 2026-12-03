from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.poll_audience import PollAudience, check_poll_audience

if TYPE_CHECKING:
    from ..models.poll_options_item import PollOptionsItem


T = TypeVar("T", bound="Poll")


@_attrs_define
class Poll:
    """A question the admin asks readers. Per-option counts are null until the reader has voted or the poll has closed.

    Attributes:
        id (UUID):
        question (str):
        multiple (bool): True when a vote may pick several options.
        audience (PollAudience): ALL lets every signed-in account vote; PATRONS only accounts with an active Patreon
            membership.
        closes_at (datetime.datetime | None): Null keeps the poll open until it is closed by hand.
        is_open (bool):
        voter_count (int): Accounts that voted.
        options (list[PollOptionsItem]):
        my_vote (list[UUID] | None): The option ids the reader picked, or null when they have not voted (or are signed
            out).
        can_vote (bool): The reader is signed in
        restricted (bool): A patron poll the reader may not vote on (signed out or not a patron).
        created_at (datetime.datetime):
    """

    id: UUID
    question: str
    multiple: bool
    audience: PollAudience
    closes_at: datetime.datetime | None
    is_open: bool
    voter_count: int
    options: list[PollOptionsItem]
    my_vote: list[UUID] | None
    can_vote: bool
    restricted: bool
    created_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        question = self.question

        multiple = self.multiple

        audience: str = self.audience

        closes_at: None | str
        if isinstance(self.closes_at, datetime.datetime):
            closes_at = self.closes_at.isoformat()
        else:
            closes_at = self.closes_at

        is_open = self.is_open

        voter_count = self.voter_count

        options = []
        for options_item_data in self.options:
            options_item = options_item_data.to_dict()
            options.append(options_item)

        my_vote: list[str] | None
        if isinstance(self.my_vote, list):
            my_vote = []
            for my_vote_type_0_item_data in self.my_vote:
                my_vote_type_0_item = str(my_vote_type_0_item_data)
                my_vote.append(my_vote_type_0_item)

        else:
            my_vote = self.my_vote

        can_vote = self.can_vote

        restricted = self.restricted

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "question": question,
                "multiple": multiple,
                "audience": audience,
                "closesAt": closes_at,
                "isOpen": is_open,
                "voterCount": voter_count,
                "options": options,
                "myVote": my_vote,
                "canVote": can_vote,
                "restricted": restricted,
                "createdAt": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.poll_options_item import PollOptionsItem  # noqa: PLC0415

        _src = dict(src_dict)
        id = UUID(_src.pop("id"))

        question = _src.pop("question")

        multiple = _src.pop("multiple")

        audience = check_poll_audience(_src.pop("audience"))

        def _parse_closes_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                closes_at_type_0 = datetime.datetime.fromisoformat(data)

                return closes_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        closes_at = _parse_closes_at(_src.pop("closesAt"))

        is_open = _src.pop("isOpen")

        voter_count = _src.pop("voterCount")

        options = []
        _options = _src.pop("options")
        for options_item_data in _options:
            options_item = PollOptionsItem.from_dict(options_item_data)

            options.append(options_item)

        def _parse_my_vote(data: object) -> list[UUID] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                my_vote_type_0 = []
                _my_vote_type_0 = data
                for my_vote_type_0_item_data in _my_vote_type_0:
                    my_vote_type_0_item = UUID(my_vote_type_0_item_data)

                    my_vote_type_0.append(my_vote_type_0_item)

                return my_vote_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None, data)

        my_vote = _parse_my_vote(_src.pop("myVote"))

        can_vote = _src.pop("canVote")

        restricted = _src.pop("restricted")

        created_at = datetime.datetime.fromisoformat(_src.pop("createdAt"))

        poll = cls(
            id=id,
            question=question,
            multiple=multiple,
            audience=audience,
            closes_at=closes_at,
            is_open=is_open,
            voter_count=voter_count,
            options=options,
            my_vote=my_vote,
            can_vote=can_vote,
            restricted=restricted,
            created_at=created_at,
        )

        poll.additional_properties = _src
        return poll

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
