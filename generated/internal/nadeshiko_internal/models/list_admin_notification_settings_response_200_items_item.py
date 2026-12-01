from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.list_admin_notification_settings_response_200_items_item_area import (
    ListAdminNotificationSettingsResponse200ItemsItemArea,
    check_list_admin_notification_settings_response_200_items_item_area,
)
from ..models.list_admin_notification_settings_response_200_items_item_trigger import (
    ListAdminNotificationSettingsResponse200ItemsItemTrigger,
    check_list_admin_notification_settings_response_200_items_item_trigger,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.list_admin_notification_settings_response_200_items_item_channels import (
        ListAdminNotificationSettingsResponse200ItemsItemChannels,
    )
    from ..models.list_admin_notification_settings_response_200_items_item_default_params import (
        ListAdminNotificationSettingsResponse200ItemsItemDefaultParams,
    )
    from ..models.list_admin_notification_settings_response_200_items_item_param_fields_item import (
        ListAdminNotificationSettingsResponse200ItemsItemParamFieldsItem,
    )
    from ..models.list_admin_notification_settings_response_200_items_item_params import (
        ListAdminNotificationSettingsResponse200ItemsItemParams,
    )
    from ..models.list_admin_notification_settings_response_200_items_item_stats_7d import (
        ListAdminNotificationSettingsResponse200ItemsItemStats7D,
    )


T = TypeVar("T", bound="ListAdminNotificationSettingsResponse200ItemsItem")


@_attrs_define
class ListAdminNotificationSettingsResponse200ItemsItem:
    """
    Attributes:
        kind (str):
        label (str):
        description (str):
        area (ListAdminNotificationSettingsResponse200ItemsItemArea):
        trigger (ListAdminNotificationSettingsResponse200ItemsItemTrigger):
        channels (ListAdminNotificationSettingsResponse200ItemsItemChannels):
        pinned (bool):
        groupable (bool):
        always_enabled (bool):
        site_enabled (bool):
        email_enabled (bool):
        editable_template (bool):
        params (ListAdminNotificationSettingsResponse200ItemsItemParams):
        default_params (ListAdminNotificationSettingsResponse200ItemsItemDefaultParams):
        param_fields (list[ListAdminNotificationSettingsResponse200ItemsItemParamFieldsItem]):
        stats7d (ListAdminNotificationSettingsResponse200ItemsItemStats7D):
        schedule (None | str | Unset):
        site_category (None | str | Unset):
        email_category (None | str | Unset):
        email_from (None | str | Unset):
        default_subject (None | str | Unset):
        default_body_markdown (None | str | Unset):
        subject_override (None | str | Unset):
        body_override (None | str | Unset):
        allowed_variables (list[str] | Unset):
        required_variables (list[str] | Unset):
        updated_at (datetime.datetime | None | Unset):
    """

    kind: str
    label: str
    description: str
    area: ListAdminNotificationSettingsResponse200ItemsItemArea
    trigger: ListAdminNotificationSettingsResponse200ItemsItemTrigger
    channels: ListAdminNotificationSettingsResponse200ItemsItemChannels
    pinned: bool
    groupable: bool
    always_enabled: bool
    site_enabled: bool
    email_enabled: bool
    editable_template: bool
    params: ListAdminNotificationSettingsResponse200ItemsItemParams
    default_params: ListAdminNotificationSettingsResponse200ItemsItemDefaultParams
    param_fields: list[ListAdminNotificationSettingsResponse200ItemsItemParamFieldsItem]
    stats7d: ListAdminNotificationSettingsResponse200ItemsItemStats7D
    schedule: None | str | Unset = UNSET
    site_category: None | str | Unset = UNSET
    email_category: None | str | Unset = UNSET
    email_from: None | str | Unset = UNSET
    default_subject: None | str | Unset = UNSET
    default_body_markdown: None | str | Unset = UNSET
    subject_override: None | str | Unset = UNSET
    body_override: None | str | Unset = UNSET
    allowed_variables: list[str] | Unset = UNSET
    required_variables: list[str] | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        label = self.label

        description = self.description

        area: str = self.area

        trigger: str = self.trigger

        channels = self.channels.to_dict()

        pinned = self.pinned

        groupable = self.groupable

        always_enabled = self.always_enabled

        site_enabled = self.site_enabled

        email_enabled = self.email_enabled

        editable_template = self.editable_template

        params = self.params.to_dict()

        default_params = self.default_params.to_dict()

        param_fields = []
        for param_fields_item_data in self.param_fields:
            param_fields_item = param_fields_item_data.to_dict()
            param_fields.append(param_fields_item)

        stats7d = self.stats7d.to_dict()

        schedule: None | str | Unset
        if isinstance(self.schedule, Unset):
            schedule = UNSET
        else:
            schedule = self.schedule

        site_category: None | str | Unset
        if isinstance(self.site_category, Unset):
            site_category = UNSET
        else:
            site_category = self.site_category

        email_category: None | str | Unset
        if isinstance(self.email_category, Unset):
            email_category = UNSET
        else:
            email_category = self.email_category

        email_from: None | str | Unset
        if isinstance(self.email_from, Unset):
            email_from = UNSET
        else:
            email_from = self.email_from

        default_subject: None | str | Unset
        if isinstance(self.default_subject, Unset):
            default_subject = UNSET
        else:
            default_subject = self.default_subject

        default_body_markdown: None | str | Unset
        if isinstance(self.default_body_markdown, Unset):
            default_body_markdown = UNSET
        else:
            default_body_markdown = self.default_body_markdown

        subject_override: None | str | Unset
        if isinstance(self.subject_override, Unset):
            subject_override = UNSET
        else:
            subject_override = self.subject_override

        body_override: None | str | Unset
        if isinstance(self.body_override, Unset):
            body_override = UNSET
        else:
            body_override = self.body_override

        allowed_variables: list[str] | Unset = UNSET
        if not isinstance(self.allowed_variables, Unset):
            allowed_variables = self.allowed_variables

        required_variables: list[str] | Unset = UNSET
        if not isinstance(self.required_variables, Unset):
            required_variables = self.required_variables

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "label": label,
                "description": description,
                "area": area,
                "trigger": trigger,
                "channels": channels,
                "pinned": pinned,
                "groupable": groupable,
                "alwaysEnabled": always_enabled,
                "siteEnabled": site_enabled,
                "emailEnabled": email_enabled,
                "editableTemplate": editable_template,
                "params": params,
                "defaultParams": default_params,
                "paramFields": param_fields,
                "stats7d": stats7d,
            }
        )
        if schedule is not UNSET:
            field_dict["schedule"] = schedule
        if site_category is not UNSET:
            field_dict["siteCategory"] = site_category
        if email_category is not UNSET:
            field_dict["emailCategory"] = email_category
        if email_from is not UNSET:
            field_dict["emailFrom"] = email_from
        if default_subject is not UNSET:
            field_dict["defaultSubject"] = default_subject
        if default_body_markdown is not UNSET:
            field_dict["defaultBodyMarkdown"] = default_body_markdown
        if subject_override is not UNSET:
            field_dict["subjectOverride"] = subject_override
        if body_override is not UNSET:
            field_dict["bodyOverride"] = body_override
        if allowed_variables is not UNSET:
            field_dict["allowedVariables"] = allowed_variables
        if required_variables is not UNSET:
            field_dict["requiredVariables"] = required_variables
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_admin_notification_settings_response_200_items_item_channels import (
            ListAdminNotificationSettingsResponse200ItemsItemChannels,  # noqa: PLC0415
        )
        from ..models.list_admin_notification_settings_response_200_items_item_default_params import (
            ListAdminNotificationSettingsResponse200ItemsItemDefaultParams,  # noqa: PLC0415
        )
        from ..models.list_admin_notification_settings_response_200_items_item_param_fields_item import (
            ListAdminNotificationSettingsResponse200ItemsItemParamFieldsItem,  # noqa: PLC0415
        )
        from ..models.list_admin_notification_settings_response_200_items_item_params import (
            ListAdminNotificationSettingsResponse200ItemsItemParams,  # noqa: PLC0415
        )
        from ..models.list_admin_notification_settings_response_200_items_item_stats_7d import (
            ListAdminNotificationSettingsResponse200ItemsItemStats7D,  # noqa: PLC0415
        )

        _src = dict(src_dict)
        kind = _src.pop("kind")

        label = _src.pop("label")

        description = _src.pop("description")

        area = check_list_admin_notification_settings_response_200_items_item_area(_src.pop("area"))

        trigger = check_list_admin_notification_settings_response_200_items_item_trigger(
            _src.pop("trigger")
        )

        channels = ListAdminNotificationSettingsResponse200ItemsItemChannels.from_dict(
            _src.pop("channels")
        )

        pinned = _src.pop("pinned")

        groupable = _src.pop("groupable")

        always_enabled = _src.pop("alwaysEnabled")

        site_enabled = _src.pop("siteEnabled")

        email_enabled = _src.pop("emailEnabled")

        editable_template = _src.pop("editableTemplate")

        params = ListAdminNotificationSettingsResponse200ItemsItemParams.from_dict(
            _src.pop("params")
        )

        default_params = ListAdminNotificationSettingsResponse200ItemsItemDefaultParams.from_dict(
            _src.pop("defaultParams")
        )

        param_fields = []
        _param_fields = _src.pop("paramFields")
        for param_fields_item_data in _param_fields:
            param_fields_item = (
                ListAdminNotificationSettingsResponse200ItemsItemParamFieldsItem.from_dict(
                    param_fields_item_data
                )
            )

            param_fields.append(param_fields_item)

        stats7d = ListAdminNotificationSettingsResponse200ItemsItemStats7D.from_dict(
            _src.pop("stats7d")
        )

        def _parse_schedule(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        schedule = _parse_schedule(_src.pop("schedule", UNSET))

        def _parse_site_category(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        site_category = _parse_site_category(_src.pop("siteCategory", UNSET))

        def _parse_email_category(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email_category = _parse_email_category(_src.pop("emailCategory", UNSET))

        def _parse_email_from(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email_from = _parse_email_from(_src.pop("emailFrom", UNSET))

        def _parse_default_subject(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_subject = _parse_default_subject(_src.pop("defaultSubject", UNSET))

        def _parse_default_body_markdown(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_body_markdown = _parse_default_body_markdown(_src.pop("defaultBodyMarkdown", UNSET))

        def _parse_subject_override(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        subject_override = _parse_subject_override(_src.pop("subjectOverride", UNSET))

        def _parse_body_override(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        body_override = _parse_body_override(_src.pop("bodyOverride", UNSET))

        allowed_variables = cast(list[str], _src.pop("allowedVariables", UNSET))

        required_variables = cast(list[str], _src.pop("requiredVariables", UNSET))

        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(_src.pop("updatedAt", UNSET))

        list_admin_notification_settings_response_200_items_item = cls(
            kind=kind,
            label=label,
            description=description,
            area=area,
            trigger=trigger,
            channels=channels,
            pinned=pinned,
            groupable=groupable,
            always_enabled=always_enabled,
            site_enabled=site_enabled,
            email_enabled=email_enabled,
            editable_template=editable_template,
            params=params,
            default_params=default_params,
            param_fields=param_fields,
            stats7d=stats7d,
            schedule=schedule,
            site_category=site_category,
            email_category=email_category,
            email_from=email_from,
            default_subject=default_subject,
            default_body_markdown=default_body_markdown,
            subject_override=subject_override,
            body_override=body_override,
            allowed_variables=allowed_variables,
            required_variables=required_variables,
            updated_at=updated_at,
        )

        list_admin_notification_settings_response_200_items_item.additional_properties = _src
        return list_admin_notification_settings_response_200_items_item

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
