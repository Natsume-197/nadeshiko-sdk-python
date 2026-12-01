from typing import Literal

GetAdminUsersWithProvidersRole = Literal["ADMIN", "MOD", "PATREON", "USER"]

GET_ADMIN_USERS_WITH_PROVIDERS_ROLE_VALUES: set[GetAdminUsersWithProvidersRole] = {
    "ADMIN",
    "MOD",
    "PATREON",
    "USER",
}


def check_get_admin_users_with_providers_role(value: str) -> GetAdminUsersWithProvidersRole:
    if value in GET_ADMIN_USERS_WITH_PROVIDERS_ROLE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_ADMIN_USERS_WITH_PROVIDERS_ROLE_VALUES!r}"
    )
