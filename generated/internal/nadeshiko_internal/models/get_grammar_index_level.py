from typing import Literal

GetGrammarIndexLevel = Literal["N1", "N2", "N3", "N4", "N5", "NON_JLPT"]

GET_GRAMMAR_INDEX_LEVEL_VALUES: set[GetGrammarIndexLevel] = {
    "N1",
    "N2",
    "N3",
    "N4",
    "N5",
    "NON_JLPT",
}


def check_get_grammar_index_level(value: str) -> GetGrammarIndexLevel:
    if value in GET_GRAMMAR_INDEX_LEVEL_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_GRAMMAR_INDEX_LEVEL_VALUES!r}"
    )
