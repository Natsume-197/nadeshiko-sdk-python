from typing import Literal

ListAdminFeedbackStatus = Literal["all", "handled", "open"]

LIST_ADMIN_FEEDBACK_STATUS_VALUES: set[ListAdminFeedbackStatus] = {
    "all",
    "handled",
    "open",
}


def check_list_admin_feedback_status(value: str) -> ListAdminFeedbackStatus:
    if value in LIST_ADMIN_FEEDBACK_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_ADMIN_FEEDBACK_STATUS_VALUES!r}"
    )
