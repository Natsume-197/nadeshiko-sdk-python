from typing import Literal

ListPollsStatus = Literal["CLOSED", "OPEN"]

LIST_POLLS_STATUS_VALUES: set[ListPollsStatus] = {
    "CLOSED",
    "OPEN",
}


def check_list_polls_status(value: str) -> ListPollsStatus:
    if value in LIST_POLLS_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_POLLS_STATUS_VALUES!r}")
