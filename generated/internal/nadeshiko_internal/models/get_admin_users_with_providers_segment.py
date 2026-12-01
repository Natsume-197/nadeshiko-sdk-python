from typing import Literal

GetAdminUsersWithProvidersSegment = Literal["overrides", "patrons"]

GET_ADMIN_USERS_WITH_PROVIDERS_SEGMENT_VALUES: set[GetAdminUsersWithProvidersSegment] = {
    "overrides",
    "patrons",
}


def check_get_admin_users_with_providers_segment(value: str) -> GetAdminUsersWithProvidersSegment:
    if value in GET_ADMIN_USERS_WITH_PROVIDERS_SEGMENT_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_ADMIN_USERS_WITH_PROVIDERS_SEGMENT_VALUES!r}"
    )
