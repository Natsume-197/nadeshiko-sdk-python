from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_401 import Error401
from ...models.error_403 import Error403
from ...models.error_429 import Error429
from ...models.error_500 import Error500
from ...models.list_admin_feedback_response_200 import ListAdminFeedbackResponse200
from ...models.list_admin_feedback_status import (
    ListAdminFeedbackStatus,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    status: ListAdminFeedbackStatus | Unset = "open",
    search: str | Unset = UNSET,
    limit: int | Unset = 25,
    offset: int | Unset = 0,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    params["search"] = search

    params["limit"] = limit

    params["offset"] = offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/admin/feedback",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error401 | Error403 | Error429 | Error500 | ListAdminFeedbackResponse200 | None:
    if response.status_code == 200:
        response_200 = ListAdminFeedbackResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = Error401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error403.from_dict(response.json())

        return response_403

    if response.status_code == 429:
        response_429 = Error429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = Error500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error401 | Error403 | Error429 | Error500 | ListAdminFeedbackResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    status: ListAdminFeedbackStatus | Unset = "open",
    search: str | Unset = UNSET,
    limit: int | Unset = 25,
    offset: int | Unset = 0,
) -> Response[Error401 | Error403 | Error429 | Error500 | ListAdminFeedbackResponse200]:
    """List feedback sent from the site

     Newest first. Reading the inbox does not touch the notification email each
    submission sends.

    Args:
        status (ListAdminFeedbackStatus | Unset):  Default: 'open'.
        search (str | Unset):
        limit (int | Unset):  Default: 25.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error401 | Error403 | Error429 | Error500 | ListAdminFeedbackResponse200]
    """

    kwargs = _get_kwargs(
        status=status,
        search=search,
        limit=limit,
        offset=offset,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    status: ListAdminFeedbackStatus | Unset = "open",
    search: str | Unset = UNSET,
    limit: int | Unset = 25,
    offset: int | Unset = 0,
) -> Error401 | Error403 | Error429 | Error500 | ListAdminFeedbackResponse200 | None:
    """List feedback sent from the site

     Newest first. Reading the inbox does not touch the notification email each
    submission sends.

    Args:
        status (ListAdminFeedbackStatus | Unset):  Default: 'open'.
        search (str | Unset):
        limit (int | Unset):  Default: 25.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error401 | Error403 | Error429 | Error500 | ListAdminFeedbackResponse200
    """

    return sync_detailed(
        client=client,
        status=status,
        search=search,
        limit=limit,
        offset=offset,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    status: ListAdminFeedbackStatus | Unset = "open",
    search: str | Unset = UNSET,
    limit: int | Unset = 25,
    offset: int | Unset = 0,
) -> Response[Error401 | Error403 | Error429 | Error500 | ListAdminFeedbackResponse200]:
    """List feedback sent from the site

     Newest first. Reading the inbox does not touch the notification email each
    submission sends.

    Args:
        status (ListAdminFeedbackStatus | Unset):  Default: 'open'.
        search (str | Unset):
        limit (int | Unset):  Default: 25.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error401 | Error403 | Error429 | Error500 | ListAdminFeedbackResponse200]
    """

    kwargs = _get_kwargs(
        status=status,
        search=search,
        limit=limit,
        offset=offset,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    status: ListAdminFeedbackStatus | Unset = "open",
    search: str | Unset = UNSET,
    limit: int | Unset = 25,
    offset: int | Unset = 0,
) -> Error401 | Error403 | Error429 | Error500 | ListAdminFeedbackResponse200 | None:
    """List feedback sent from the site

     Newest first. Reading the inbox does not touch the notification email each
    submission sends.

    Args:
        status (ListAdminFeedbackStatus | Unset):  Default: 'open'.
        search (str | Unset):
        limit (int | Unset):  Default: 25.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error401 | Error403 | Error429 | Error500 | ListAdminFeedbackResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            status=status,
            search=search,
            limit=limit,
            offset=offset,
        )
    ).parsed
