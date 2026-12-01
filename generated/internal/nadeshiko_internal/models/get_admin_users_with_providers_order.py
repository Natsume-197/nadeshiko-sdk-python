from typing import Literal

GetAdminUsersWithProvidersOrder = Literal["asc", "desc"]

GET_ADMIN_USERS_WITH_PROVIDERS_ORDER_VALUES: set[GetAdminUsersWithProvidersOrder] = {
    "asc",
    "desc",
}


def check_get_admin_users_with_providers_order(value: str) -> GetAdminUsersWithProvidersOrder:
    if value in GET_ADMIN_USERS_WITH_PROVIDERS_ORDER_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_ADMIN_USERS_WITH_PROVIDERS_ORDER_VALUES!r}"
    )
