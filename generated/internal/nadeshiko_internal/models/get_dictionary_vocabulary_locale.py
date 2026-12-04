from typing import Literal

GetDictionaryVocabularyLocale = Literal["en", "es"]

GET_DICTIONARY_VOCABULARY_LOCALE_VALUES: set[GetDictionaryVocabularyLocale] = {
    "en",
    "es",
}


def check_get_dictionary_vocabulary_locale(value: str) -> GetDictionaryVocabularyLocale:
    if value in GET_DICTIONARY_VOCABULARY_LOCALE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_DICTIONARY_VOCABULARY_LOCALE_VALUES!r}"
    )
