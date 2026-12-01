from typing import Literal

GetAdminUsersWithProvidersStatus = Literal["active", "banned"]

GET_ADMIN_USERS_WITH_PROVIDERS_STATUS_VALUES: set[GetAdminUsersWithProvidersStatus] = {
    "active",
    "banned",
}


def check_get_admin_users_with_providers_status(value: str) -> GetAdminUsersWithProvidersStatus:
    if value in GET_ADMIN_USERS_WITH_PROVIDERS_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_ADMIN_USERS_WITH_PROVIDERS_STATUS_VALUES!r}"
    )
