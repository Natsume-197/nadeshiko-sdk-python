from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_grammar_lesson_response_200_level import (
    GetGrammarLessonResponse200Level,
    check_get_grammar_lesson_response_200_level,
)

if TYPE_CHECKING:
    from ..models.get_grammar_lesson_response_200_media import GetGrammarLessonResponse200Media
    from ..models.get_grammar_lesson_response_200_next_type_0 import (
        GetGrammarLessonResponse200NextType0,
    )
    from ..models.get_grammar_lesson_response_200_previous_type_0 import (
        GetGrammarLessonResponse200PreviousType0,
    )
    from ..models.get_grammar_lesson_response_200_text import GetGrammarLessonResponse200Text
    from ..models.get_grammar_lesson_response_200_unit import GetGrammarLessonResponse200Unit
    from ..models.grammar_example import GrammarExample
    from ..models.grammar_sentence import GrammarSentence


T = TypeVar("T", bound="GetGrammarLessonResponse200")


@_attrs_define
class GetGrammarLessonResponse200:
    """
    Attributes:
        slug (str):
        level (GetGrammarLessonResponse200Level):
        unit (GetGrammarLessonResponse200Unit):
        order (int):
        pattern (str):
        search (bool): Whether the point's rule is precise enough to filter search by.
        search_slug (str): The point whose sentences "every sentence" lists (this one, or its parent).
        sentence_count (int):
        text (GetGrammarLessonResponse200Text): The lesson text as written in the point's YAML (meaning, summary,
            details, structure, usage, synonyms, related).
        previous (GetGrammarLessonResponse200PreviousType0 | None):
        next_ (GetGrammarLessonResponse200NextType0 | None):
        existing (list[str]): Linked points (synonyms, related) that have a lesson.
        examples (list[GrammarExample]): The sentence chosen for each slot (`standard.0`, `formal.1`, `usage.2.0`); a
            slot with no fitting sentence is absent.
        scenes (list[GrammarSentence]):
        media (GetGrammarLessonResponse200Media): The titles of the sentences, by media public id.
    """

    slug: str
    level: GetGrammarLessonResponse200Level
    unit: GetGrammarLessonResponse200Unit
    order: int
    pattern: str
    search: bool
    search_slug: str
    sentence_count: int
    text: GetGrammarLessonResponse200Text
    previous: GetGrammarLessonResponse200PreviousType0 | None
    next_: GetGrammarLessonResponse200NextType0 | None
    existing: list[str]
    examples: list[GrammarExample]
    scenes: list[GrammarSentence]
    media: GetGrammarLessonResponse200Media
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_grammar_lesson_response_200_next_type_0 import (
            GetGrammarLessonResponse200NextType0,  # noqa: PLC0415
        )
        from ..models.get_grammar_lesson_response_200_previous_type_0 import (
            GetGrammarLessonResponse200PreviousType0,  # noqa: PLC0415
        )

        slug = self.slug

        level: str = self.level

        unit = self.unit.to_dict()

        order = self.order

        pattern = self.pattern

        search = self.search

        search_slug = self.search_slug

        sentence_count = self.sentence_count

        text = self.text.to_dict()

        previous: dict[str, Any] | None
        if isinstance(self.previous, GetGrammarLessonResponse200PreviousType0):
            previous = self.previous.to_dict()
        else:
            previous = self.previous

        next_: dict[str, Any] | None
        if isinstance(self.next_, GetGrammarLessonResponse200NextType0):
            next_ = self.next_.to_dict()
        else:
            next_ = self.next_

        existing = self.existing

        examples = []
        for examples_item_data in self.examples:
            examples_item = examples_item_data.to_dict()
            examples.append(examples_item)

        scenes = []
        for scenes_item_data in self.scenes:
            scenes_item = scenes_item_data.to_dict()
            scenes.append(scenes_item)

        media = self.media.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "slug": slug,
                "level": level,
                "unit": unit,
                "order": order,
                "pattern": pattern,
                "search": search,
                "searchSlug": search_slug,
                "sentenceCount": sentence_count,
                "text": text,
                "previous": previous,
                "next": next_,
                "existing": existing,
                "examples": examples,
                "scenes": scenes,
                "media": media,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_grammar_lesson_response_200_media import GetGrammarLessonResponse200Media  # noqa: PLC0415
        from ..models.get_grammar_lesson_response_200_next_type_0 import (
            GetGrammarLessonResponse200NextType0,  # noqa: PLC0415
        )
        from ..models.get_grammar_lesson_response_200_previous_type_0 import (
            GetGrammarLessonResponse200PreviousType0,  # noqa: PLC0415
        )
        from ..models.get_grammar_lesson_response_200_text import GetGrammarLessonResponse200Text  # noqa: PLC0415
        from ..models.get_grammar_lesson_response_200_unit import GetGrammarLessonResponse200Unit  # noqa: PLC0415
        from ..models.grammar_example import GrammarExample  # noqa: PLC0415
        from ..models.grammar_sentence import GrammarSentence  # noqa: PLC0415

        _src = dict(src_dict)
        slug = _src.pop("slug")

        level = check_get_grammar_lesson_response_200_level(_src.pop("level"))

        unit = GetGrammarLessonResponse200Unit.from_dict(_src.pop("unit"))

        order = _src.pop("order")

        pattern = _src.pop("pattern")

        search = _src.pop("search")

        search_slug = _src.pop("searchSlug")

        sentence_count = _src.pop("sentenceCount")

        text = GetGrammarLessonResponse200Text.from_dict(_src.pop("text"))

        def _parse_previous(data: object) -> GetGrammarLessonResponse200PreviousType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                previous_type_0 = GetGrammarLessonResponse200PreviousType0.from_dict(data)

                return previous_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetGrammarLessonResponse200PreviousType0 | None, data)

        previous = _parse_previous(_src.pop("previous"))

        def _parse_next_(data: object) -> GetGrammarLessonResponse200NextType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                next_type_0 = GetGrammarLessonResponse200NextType0.from_dict(data)

                return next_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetGrammarLessonResponse200NextType0 | None, data)

        next_ = _parse_next_(_src.pop("next"))

        existing = cast(list[str], _src.pop("existing"))

        examples = []
        _examples = _src.pop("examples")
        for examples_item_data in _examples:
            examples_item = GrammarExample.from_dict(examples_item_data)

            examples.append(examples_item)

        scenes = []
        _scenes = _src.pop("scenes")
        for scenes_item_data in _scenes:
            scenes_item = GrammarSentence.from_dict(scenes_item_data)

            scenes.append(scenes_item)

        media = GetGrammarLessonResponse200Media.from_dict(_src.pop("media"))

        get_grammar_lesson_response_200 = cls(
            slug=slug,
            level=level,
            unit=unit,
            order=order,
            pattern=pattern,
            search=search,
            search_slug=search_slug,
            sentence_count=sentence_count,
            text=text,
            previous=previous,
            next_=next_,
            existing=existing,
            examples=examples,
            scenes=scenes,
            media=media,
        )

        get_grammar_lesson_response_200.additional_properties = _src
        return get_grammar_lesson_response_200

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
