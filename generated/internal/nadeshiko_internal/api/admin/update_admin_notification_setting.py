from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_400 import Error400
from ...models.error_401 import Error401
from ...models.error_403 import Error403
from ...models.error_404 import Error404
from ...models.error_500 import Error500
from ...models.update_admin_notification_setting_body import UpdateAdminNotificationSettingBody
from ...models.update_admin_notification_setting_response_200 import (
    UpdateAdminNotificationSettingResponse200,
)
from ...types import Response


def _get_kwargs(
    kind: str,
    *,
    body: UpdateAdminNotificationSettingBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/admin/notification-settings/{kind}".format(
            kind=quote(str(kind), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    Error400
    | Error401
    | Error403
    | Error404
    | Error500
    | UpdateAdminNotificationSettingResponse200
    | None
):
    if response.status_code == 200:
        response_200 = UpdateAdminNotificationSettingResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Error404.from_dict(response.json())

        return response_404

    if response.status_code == 500:
        response_500 = Error500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Error400 | Error401 | Error403 | Error404 | Error500 | UpdateAdminNotificationSettingResponse200
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    kind: str,
    *,
    client: AuthenticatedClient,
    body: UpdateAdminNotificationSettingBody,
) -> Response[
    Error400 | Error401 | Error403 | Error404 | Error500 | UpdateAdminNotificationSettingResponse200
]:
    """Update runtime toggles, parameters, or template overrides for a notification/email kind

    Args:
        kind (str):
        body (UpdateAdminNotificationSettingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error400 | Error401 | Error403 | Error404 | Error500 | UpdateAdminNotificationSettingResponse200]
    """

    kwargs = _get_kwargs(
        kind=kind,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    kind: str,
    *,
    client: AuthenticatedClient,
    body: UpdateAdminNotificationSettingBody,
) -> (
    Error400
    | Error401
    | Error403
    | Error404
    | Error500
    | UpdateAdminNotificationSettingResponse200
    | None
):
    """Update runtime toggles, parameters, or template overrides for a notification/email kind

    Args:
        kind (str):
        body (UpdateAdminNotificationSettingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error400 | Error401 | Error403 | Error404 | Error500 | UpdateAdminNotificationSettingResponse200
    """

    return sync_detailed(
        kind=kind,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    kind: str,
    *,
    client: AuthenticatedClient,
    body: UpdateAdminNotificationSettingBody,
) -> Response[
    Error400 | Error401 | Error403 | Error404 | Error500 | UpdateAdminNotificationSettingResponse200
]:
    """Update runtime toggles, parameters, or template overrides for a notification/email kind

    Args:
        kind (str):
        body (UpdateAdminNotificationSettingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error400 | Error401 | Error403 | Error404 | Error500 | UpdateAdminNotificationSettingResponse200]
    """

    kwargs = _get_kwargs(
        kind=kind,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    kind: str,
    *,
    client: AuthenticatedClient,
    body: UpdateAdminNotificationSettingBody,
) -> (
    Error400
    | Error401
    | Error403
    | Error404
    | Error500
    | UpdateAdminNotificationSettingResponse200
    | None
):
    """Update runtime toggles, parameters, or template overrides for a notification/email kind

    Args:
        kind (str):
        body (UpdateAdminNotificationSettingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error400 | Error401 | Error403 | Error404 | Error500 | UpdateAdminNotificationSettingResponse200
    """

    return (
        await asyncio_detailed(
            kind=kind,
            client=client,
            body=body,
        )
    ).parsed
