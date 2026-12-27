from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.user_export_response_study_anki import UserExportResponseStudyAnki
    from ..models.user_export_response_study_cards_item import UserExportResponseStudyCardsItem
    from ..models.user_export_response_study_decks_item import UserExportResponseStudyDecksItem
    from ..models.user_export_response_study_settings import UserExportResponseStudySettings
    from ..models.user_export_response_study_watched_item import UserExportResponseStudyWatchedItem


T = TypeVar("T", bound="UserExportResponseStudy")


@_attrs_define
class UserExportResponseStudy:
    """The words the reader studies on the site, in the shape of the backup that the study
    settings offer: `settings`; `decks`, with where their new words come from; `watched`,
    the episodes they went over the words of; and `cards`, each with its word, its deck,
    its dates, the reader's own notes and every answer it has had. Words taken out of the
    reviews are included, marked `removed`. `anki` has the Ankis the reader linked, the
    notes on their way there, the decks of theirs that they review on the site, each with
    the dates of its words, what was done with it each day and the last answers it has in
    Anki, and the answers they gave to them here. What their cards show is a copy of what
    they have in Anki and is not repeated. The study routes serve only the site, so the
    contents are not described field by field here.

        Attributes:
            settings (UserExportResponseStudySettings):
            decks (list[UserExportResponseStudyDecksItem]):
            watched (list[UserExportResponseStudyWatchedItem]):
            cards (list[UserExportResponseStudyCardsItem]):
            anki (UserExportResponseStudyAnki):
    """

    settings: UserExportResponseStudySettings
    decks: list[UserExportResponseStudyDecksItem]
    watched: list[UserExportResponseStudyWatchedItem]
    cards: list[UserExportResponseStudyCardsItem]
    anki: UserExportResponseStudyAnki
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        settings = self.settings.to_dict()

        decks = []
        for decks_item_data in self.decks:
            decks_item = decks_item_data.to_dict()
            decks.append(decks_item)

        watched = []
        for watched_item_data in self.watched:
            watched_item = watched_item_data.to_dict()
            watched.append(watched_item)

        cards = []
        for cards_item_data in self.cards:
            cards_item = cards_item_data.to_dict()
            cards.append(cards_item)

        anki = self.anki.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "settings": settings,
                "decks": decks,
                "watched": watched,
                "cards": cards,
                "anki": anki,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.user_export_response_study_anki import UserExportResponseStudyAnki  # noqa: PLC0415
        from ..models.user_export_response_study_cards_item import UserExportResponseStudyCardsItem  # noqa: PLC0415
        from ..models.user_export_response_study_decks_item import UserExportResponseStudyDecksItem  # noqa: PLC0415
        from ..models.user_export_response_study_settings import UserExportResponseStudySettings  # noqa: PLC0415
        from ..models.user_export_response_study_watched_item import (
            UserExportResponseStudyWatchedItem,  # noqa: PLC0415
        )

        _src = dict(src_dict)
        settings = UserExportResponseStudySettings.from_dict(_src.pop("settings"))

        decks = []
        _decks = _src.pop("decks")
        for decks_item_data in _decks:
            decks_item = UserExportResponseStudyDecksItem.from_dict(decks_item_data)

            decks.append(decks_item)

        watched = []
        _watched = _src.pop("watched")
        for watched_item_data in _watched:
            watched_item = UserExportResponseStudyWatchedItem.from_dict(watched_item_data)

            watched.append(watched_item)

        cards = []
        _cards = _src.pop("cards")
        for cards_item_data in _cards:
            cards_item = UserExportResponseStudyCardsItem.from_dict(cards_item_data)

            cards.append(cards_item)

        anki = UserExportResponseStudyAnki.from_dict(_src.pop("anki"))

        user_export_response_study = cls(
            settings=settings,
            decks=decks,
            watched=watched,
            cards=cards,
            anki=anki,
        )

        user_export_response_study.additional_properties = _src
        return user_export_response_study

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
