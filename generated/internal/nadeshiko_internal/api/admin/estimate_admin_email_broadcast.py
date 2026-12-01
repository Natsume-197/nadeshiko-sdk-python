from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_400 import Error400
from ...models.error_401 import Error401
from ...models.error_403 import Error403
from ...models.error_500 import Error500
from ...models.estimate_admin_email_broadcast_body import EstimateAdminEmailBroadcastBody
from ...models.estimate_admin_email_broadcast_response_200 import (
    EstimateAdminEmailBroadcastResponse200,
)
from ...types import Response


def _get_kwargs(
    *,
    body: EstimateAdminEmailBroadcastBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/admin/email-broadcasts/estimate",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error400 | Error401 | Error403 | Error500 | EstimateAdminEmailBroadcastResponse200 | None:
    if response.status_code == 200:
        response_200 = EstimateAdminEmailBroadcastResponse200.from_dict(response.json())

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

    if response.status_code == 500:
        response_500 = Error500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error400 | Error401 | Error403 | Error500 | EstimateAdminEmailBroadcastResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: EstimateAdminEmailBroadcastBody,
) -> Response[Error400 | Error401 | Error403 | Error500 | EstimateAdminEmailBroadcastResponse200]:
    """Estimate eligible opted-in recipient count for a broadcast audience

    Args:
        body (EstimateAdminEmailBroadcastBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error400 | Error401 | Error403 | Error500 | EstimateAdminEmailBroadcastResponse200]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: EstimateAdminEmailBroadcastBody,
) -> Error400 | Error401 | Error403 | Error500 | EstimateAdminEmailBroadcastResponse200 | None:
    """Estimate eligible opted-in recipient count for a broadcast audience

    Args:
        body (EstimateAdminEmailBroadcastBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error400 | Error401 | Error403 | Error500 | EstimateAdminEmailBroadcastResponse200
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: EstimateAdminEmailBroadcastBody,
) -> Response[Error400 | Error401 | Error403 | Error500 | EstimateAdminEmailBroadcastResponse200]:
    """Estimate eligible opted-in recipient count for a broadcast audience

    Args:
        body (EstimateAdminEmailBroadcastBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error400 | Error401 | Error403 | Error500 | EstimateAdminEmailBroadcastResponse200]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: EstimateAdminEmailBroadcastBody,
) -> Error400 | Error401 | Error403 | Error500 | EstimateAdminEmailBroadcastResponse200 | None:
    """Estimate eligible opted-in recipient count for a broadcast audience

    Args:
        body (EstimateAdminEmailBroadcastBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error400 | Error401 | Error403 | Error500 | EstimateAdminEmailBroadcastResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
