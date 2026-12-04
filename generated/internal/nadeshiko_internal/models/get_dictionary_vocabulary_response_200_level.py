from typing import Literal

GetDictionaryVocabularyResponse200Level = Literal["n1", "n2", "n3", "n4", "n5"]

GET_DICTIONARY_VOCABULARY_RESPONSE_200_LEVEL_VALUES: set[
    GetDictionaryVocabularyResponse200Level
] = {
    "n1",
    "n2",
    "n3",
    "n4",
    "n5",
}


def check_get_dictionary_vocabulary_response_200_level(
    value: str,
) -> GetDictionaryVocabularyResponse200Level:
    if value in GET_DICTIONARY_VOCABULARY_RESPONSE_200_LEVEL_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_DICTIONARY_VOCABULARY_RESPONSE_200_LEVEL_VALUES!r}"
    )
