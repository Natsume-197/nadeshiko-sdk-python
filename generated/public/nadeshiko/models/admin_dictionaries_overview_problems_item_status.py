from typing import Literal

AdminDictionariesOverviewProblemsItemStatus = Literal["failed", "processing"]

ADMIN_DICTIONARIES_OVERVIEW_PROBLEMS_ITEM_STATUS_VALUES: set[
    AdminDictionariesOverviewProblemsItemStatus
] = {
    "failed",
    "processing",
}


def check_admin_dictionaries_overview_problems_item_status(
    value: str,
) -> AdminDictionariesOverviewProblemsItemStatus:
    if value in ADMIN_DICTIONARIES_OVERVIEW_PROBLEMS_ITEM_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ADMIN_DICTIONARIES_OVERVIEW_PROBLEMS_ITEM_STATUS_VALUES!r}"
    )
