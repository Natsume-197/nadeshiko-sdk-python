from typing import Literal

GetGrammarSearchableResponse200PointsItemLevel = Literal["N1", "N2", "N3", "N4", "N5", "NON_JLPT"]

GET_GRAMMAR_SEARCHABLE_RESPONSE_200_POINTS_ITEM_LEVEL_VALUES: set[
    GetGrammarSearchableResponse200PointsItemLevel
] = {
    "N1",
    "N2",
    "N3",
    "N4",
    "N5",
    "NON_JLPT",
}


def check_get_grammar_searchable_response_200_points_item_level(
    value: str,
) -> GetGrammarSearchableResponse200PointsItemLevel:
    if value in GET_GRAMMAR_SEARCHABLE_RESPONSE_200_POINTS_ITEM_LEVEL_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_GRAMMAR_SEARCHABLE_RESPONSE_200_POINTS_ITEM_LEVEL_VALUES!r}"
    )
