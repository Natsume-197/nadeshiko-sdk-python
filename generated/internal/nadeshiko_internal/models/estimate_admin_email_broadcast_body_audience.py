from typing import Literal

EstimateAdminEmailBroadcastBodyAudience = Literal[
    "ACTIVE_DAYS", "ALL_OPTED_IN", "PATRONS", "SPECIFIC_USERS"
]

ESTIMATE_ADMIN_EMAIL_BROADCAST_BODY_AUDIENCE_VALUES: set[
    EstimateAdminEmailBroadcastBodyAudience
] = {
    "ACTIVE_DAYS",
    "ALL_OPTED_IN",
    "PATRONS",
    "SPECIFIC_USERS",
}


def check_estimate_admin_email_broadcast_body_audience(
    value: str,
) -> EstimateAdminEmailBroadcastBodyAudience:
    if value in ESTIMATE_ADMIN_EMAIL_BROADCAST_BODY_AUDIENCE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ESTIMATE_ADMIN_EMAIL_BROADCAST_BODY_AUDIENCE_VALUES!r}"
    )
