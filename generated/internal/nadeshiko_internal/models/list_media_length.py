from typing import Literal

ListMediaLength = Literal["LONG", "MEDIUM", "SHORT"]

LIST_MEDIA_LENGTH_VALUES: set[ListMediaLength] = {
    "LONG",
    "MEDIUM",
    "SHORT",
}


def check_list_media_length(value: str) -> ListMediaLength:
    if value in LIST_MEDIA_LENGTH_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_MEDIA_LENGTH_VALUES!r}")
