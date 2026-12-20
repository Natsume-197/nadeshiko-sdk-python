from typing import Literal

ListMediaSort = Literal["EASIEST", "HARDEST", "LONGEST", "MOST_SENTENCES", "RECENT", "SHORTEST"]

LIST_MEDIA_SORT_VALUES: set[ListMediaSort] = {
    "EASIEST",
    "HARDEST",
    "LONGEST",
    "MOST_SENTENCES",
    "RECENT",
    "SHORTEST",
}


def check_list_media_sort(value: str) -> ListMediaSort:
    if value in LIST_MEDIA_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_MEDIA_SORT_VALUES!r}")
