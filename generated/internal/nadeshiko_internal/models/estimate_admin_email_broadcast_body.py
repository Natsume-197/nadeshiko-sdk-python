from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.estimate_admin_email_broadcast_body_audience import (
    EstimateAdminEmailBroadcastBodyAudience,
    check_estimate_admin_email_broadcast_body_audience,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.estimate_admin_email_broadcast_body_audience_params import (
        EstimateAdminEmailBroadcastBodyAudienceParams,
    )


T = TypeVar("T", bound="EstimateAdminEmailBroadcastBody")


@_attrs_define
class EstimateAdminEmailBroadcastBody:
    """
    Attributes:
        audience (EstimateAdminEmailBroadcastBodyAudience):
        audience_params (EstimateAdminEmailBroadcastBodyAudienceParams | Unset):
    """

    audience: EstimateAdminEmailBroadcastBodyAudience
    audience_params: EstimateAdminEmailBroadcastBodyAudienceParams | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        audience: str = self.audience

        audience_params: dict[str, Any] | Unset = UNSET
        if not isinstance(self.audience_params, Unset):
            audience_params = self.audience_params.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "audience": audience,
            }
        )
        if audience_params is not UNSET:
            field_dict["audienceParams"] = audience_params

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.estimate_admin_email_broadcast_body_audience_params import (
            EstimateAdminEmailBroadcastBodyAudienceParams,  # noqa: PLC0415
        )

        _src = dict(src_dict)
        audience = check_estimate_admin_email_broadcast_body_audience(_src.pop("audience"))

        _audience_params = _src.pop("audienceParams", UNSET)
        audience_params: EstimateAdminEmailBroadcastBodyAudienceParams | Unset
        if isinstance(_audience_params, Unset):
            audience_params = UNSET
        else:
            audience_params = EstimateAdminEmailBroadcastBodyAudienceParams.from_dict(
                _audience_params
            )

        estimate_admin_email_broadcast_body = cls(
            audience=audience,
            audience_params=audience_params,
        )

        estimate_admin_email_broadcast_body.additional_properties = _src
        return estimate_admin_email_broadcast_body

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
