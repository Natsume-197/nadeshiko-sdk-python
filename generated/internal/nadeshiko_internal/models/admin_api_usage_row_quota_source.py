from typing import Literal

AdminApiUsageRowQuotaSource = Literal["default", "legacy_column", "override", "patreon", "tier"]

ADMIN_API_USAGE_ROW_QUOTA_SOURCE_VALUES: set[AdminApiUsageRowQuotaSource] = {
    "default",
    "legacy_column",
    "override",
    "patreon",
    "tier",
}


def check_admin_api_usage_row_quota_source(value: str) -> AdminApiUsageRowQuotaSource:
    if value in ADMIN_API_USAGE_ROW_QUOTA_SOURCE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ADMIN_API_USAGE_ROW_QUOTA_SOURCE_VALUES!r}"
    )
