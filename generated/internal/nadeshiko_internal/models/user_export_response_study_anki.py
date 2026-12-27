from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.user_export_response_study_anki_answers_item import (
        UserExportResponseStudyAnkiAnswersItem,
    )
    from ..models.user_export_response_study_anki_decks_item import (
        UserExportResponseStudyAnkiDecksItem,
    )
    from ..models.user_export_response_study_anki_links_item import (
        UserExportResponseStudyAnkiLinksItem,
    )
    from ..models.user_export_response_study_anki_notes_item import (
        UserExportResponseStudyAnkiNotesItem,
    )


T = TypeVar("T", bound="UserExportResponseStudyAnki")


@_attrs_define
class UserExportResponseStudyAnki:
    """
    Attributes:
        links (list[UserExportResponseStudyAnkiLinksItem]):
        notes (list[UserExportResponseStudyAnkiNotesItem]):
        decks (list[UserExportResponseStudyAnkiDecksItem]):
        answers (list[UserExportResponseStudyAnkiAnswersItem]):
    """

    links: list[UserExportResponseStudyAnkiLinksItem]
    notes: list[UserExportResponseStudyAnkiNotesItem]
    decks: list[UserExportResponseStudyAnkiDecksItem]
    answers: list[UserExportResponseStudyAnkiAnswersItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        links = []
        for links_item_data in self.links:
            links_item = links_item_data.to_dict()
            links.append(links_item)

        notes = []
        for notes_item_data in self.notes:
            notes_item = notes_item_data.to_dict()
            notes.append(notes_item)

        decks = []
        for decks_item_data in self.decks:
            decks_item = decks_item_data.to_dict()
            decks.append(decks_item)

        answers = []
        for answers_item_data in self.answers:
            answers_item = answers_item_data.to_dict()
            answers.append(answers_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "links": links,
                "notes": notes,
                "decks": decks,
                "answers": answers,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.user_export_response_study_anki_answers_item import (
            UserExportResponseStudyAnkiAnswersItem,  # noqa: PLC0415
        )
        from ..models.user_export_response_study_anki_decks_item import (
            UserExportResponseStudyAnkiDecksItem,  # noqa: PLC0415
        )
        from ..models.user_export_response_study_anki_links_item import (
            UserExportResponseStudyAnkiLinksItem,  # noqa: PLC0415
        )
        from ..models.user_export_response_study_anki_notes_item import (
            UserExportResponseStudyAnkiNotesItem,  # noqa: PLC0415
        )

        _src = dict(src_dict)
        links = []
        _links = _src.pop("links")
        for links_item_data in _links:
            links_item = UserExportResponseStudyAnkiLinksItem.from_dict(links_item_data)

            links.append(links_item)

        notes = []
        _notes = _src.pop("notes")
        for notes_item_data in _notes:
            notes_item = UserExportResponseStudyAnkiNotesItem.from_dict(notes_item_data)

            notes.append(notes_item)

        decks = []
        _decks = _src.pop("decks")
        for decks_item_data in _decks:
            decks_item = UserExportResponseStudyAnkiDecksItem.from_dict(decks_item_data)

            decks.append(decks_item)

        answers = []
        _answers = _src.pop("answers")
        for answers_item_data in _answers:
            answers_item = UserExportResponseStudyAnkiAnswersItem.from_dict(answers_item_data)

            answers.append(answers_item)

        user_export_response_study_anki = cls(
            links=links,
            notes=notes,
            decks=decks,
            answers=answers,
        )

        user_export_response_study_anki.additional_properties = _src
        return user_export_response_study_anki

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
