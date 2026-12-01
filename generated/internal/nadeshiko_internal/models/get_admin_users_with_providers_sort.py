from typing import Literal

GetAdminUsersWithProvidersSort = Literal["createdAt", "lastSeenAt", "name"]

GET_ADMIN_USERS_WITH_PROVIDERS_SORT_VALUES: set[GetAdminUsersWithProvidersSort] = {
    "createdAt",
    "lastSeenAt",
    "name",
}


def check_get_admin_users_with_providers_sort(value: str) -> GetAdminUsersWithProvidersSort:
    if value in GET_ADMIN_USERS_WITH_PROVIDERS_SORT_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_ADMIN_USERS_WITH_PROVIDERS_SORT_VALUES!r}"
    )
