from typing import Literal

GetGrammarLessonResponse200Level = Literal["N1", "N2", "N3", "N4", "N5"]

GET_GRAMMAR_LESSON_RESPONSE_200_LEVEL_VALUES: set[GetGrammarLessonResponse200Level] = {
    "N1",
    "N2",
    "N3",
    "N4",
    "N5",
}


def check_get_grammar_lesson_response_200_level(value: str) -> GetGrammarLessonResponse200Level:
    if value in GET_GRAMMAR_LESSON_RESPONSE_200_LEVEL_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_GRAMMAR_LESSON_RESPONSE_200_LEVEL_VALUES!r}"
    )
