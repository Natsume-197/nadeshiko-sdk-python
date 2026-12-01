from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PreviewAdminEmailTemplateResponse200")


@_attrs_define
class PreviewAdminEmailTemplateResponse200:
    """
    Attributes:
        subject (str):
        html (str):
        test_sent (bool):
    """

    subject: str
    html: str
    test_sent: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        subject = self.subject

        html = self.html

        test_sent = self.test_sent

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "subject": subject,
                "html": html,
                "testSent": test_sent,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        _src = dict(src_dict)
        subject = _src.pop("subject")

        html = _src.pop("html")

        test_sent = _src.pop("testSent")

        preview_admin_email_template_response_200 = cls(
            subject=subject,
            html=html,
            test_sent=test_sent,
        )

        preview_admin_email_template_response_200.additional_properties = _src
        return preview_admin_email_template_response_200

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
