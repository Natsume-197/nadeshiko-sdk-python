from typing import Literal

GetEpisodeWordsLocale = Literal["en", "es"]

GET_EPISODE_WORDS_LOCALE_VALUES: set[GetEpisodeWordsLocale] = {
    "en",
    "es",
}


def check_get_episode_words_locale(value: str) -> GetEpisodeWordsLocale:
    if value in GET_EPISODE_WORDS_LOCALE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_EPISODE_WORDS_LOCALE_VALUES!r}"
    )
