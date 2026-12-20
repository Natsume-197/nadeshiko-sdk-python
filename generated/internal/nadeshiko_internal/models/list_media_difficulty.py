from typing import Literal

ListMediaDifficulty = Literal["EASY", "HARD", "MEDIUM"]

LIST_MEDIA_DIFFICULTY_VALUES: set[ListMediaDifficulty] = {
    "EASY",
    "HARD",
    "MEDIUM",
}


def check_list_media_difficulty(value: str) -> ListMediaDifficulty:
    if value in LIST_MEDIA_DIFFICULTY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_MEDIA_DIFFICULTY_VALUES!r}")
