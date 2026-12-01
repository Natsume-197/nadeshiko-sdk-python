from typing import Literal

UpdateAdminUserRoleBodyRole = Literal["ADMIN", "MOD", "PATREON", "USER"]

UPDATE_ADMIN_USER_ROLE_BODY_ROLE_VALUES: set[UpdateAdminUserRoleBodyRole] = {
    "ADMIN",
    "MOD",
    "PATREON",
    "USER",
}


def check_update_admin_user_role_body_role(value: str) -> UpdateAdminUserRoleBodyRole:
    if value in UPDATE_ADMIN_USER_ROLE_BODY_ROLE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {UPDATE_ADMIN_USER_ROLE_BODY_ROLE_VALUES!r}"
    )
