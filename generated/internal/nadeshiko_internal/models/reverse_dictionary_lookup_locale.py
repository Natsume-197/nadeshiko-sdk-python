from typing import Literal

ReverseDictionaryLookupLocale = Literal["en", "es"]

REVERSE_DICTIONARY_LOOKUP_LOCALE_VALUES: set[ReverseDictionaryLookupLocale] = {
    "en",
    "es",
}


def check_reverse_dictionary_lookup_locale(value: str) -> ReverseDictionaryLookupLocale:
    if value in REVERSE_DICTIONARY_LOOKUP_LOCALE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {REVERSE_DICTIONARY_LOOKUP_LOCALE_VALUES!r}"
    )
