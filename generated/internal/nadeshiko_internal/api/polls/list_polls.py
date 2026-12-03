from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_400 import Error400
from ...models.error_429 import Error429
from ...models.error_500 import Error500
from ...models.list_polls_response_200 import ListPollsResponse200
from ...models.list_polls_status import ListPollsStatus
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    status: ListPollsStatus | Unset = "OPEN",
    page: int | Unset = 1,
    take: int | Unset = 20,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    params["page"] = page

    params["take"] = take

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/polls",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error400 | Error429 | Error500 | ListPollsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListPollsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error400.from_dict(response.json())

        return response_400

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
) -> Response[Error400 | Error429 | Error500 | ListPollsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: ListPollsStatus | Unset = "OPEN",
    page: int | Unset = 1,
    take: int | Unset = 20,
) -> Response[Error400 | Error429 | Error500 | ListPollsResponse200]:
    """List polls

     Open polls (newest first) or closed ones (most recently closed first). Public; with a session the
    reader's own
    vote is included and the counts of polls they voted on are shown.

    Args:
        status (ListPollsStatus | Unset):  Default: 'OPEN'.
        page (int | Unset):  Default: 1.
        take (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error400 | Error429 | Error500 | ListPollsResponse200]
    """

    kwargs = _get_kwargs(
        status=status,
        page=page,
        take=take,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    status: ListPollsStatus | Unset = "OPEN",
    page: int | Unset = 1,
    take: int | Unset = 20,
) -> Error400 | Error429 | Error500 | ListPollsResponse200 | None:
    """List polls

     Open polls (newest first) or closed ones (most recently closed first). Public; with a session the
    reader's own
    vote is included and the counts of polls they voted on are shown.

    Args:
        status (ListPollsStatus | Unset):  Default: 'OPEN'.
        page (int | Unset):  Default: 1.
        take (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error400 | Error429 | Error500 | ListPollsResponse200
    """

    return sync_detailed(
        client=client,
        status=status,
        page=page,
        take=take,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: ListPollsStatus | Unset = "OPEN",
    page: int | Unset = 1,
    take: int | Unset = 20,
) -> Response[Error400 | Error429 | Error500 | ListPollsResponse200]:
    """List polls

     Open polls (newest first) or closed ones (most recently closed first). Public; with a session the
    reader's own
    vote is included and the counts of polls they voted on are shown.

    Args:
        status (ListPollsStatus | Unset):  Default: 'OPEN'.
        page (int | Unset):  Default: 1.
        take (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error400 | Error429 | Error500 | ListPollsResponse200]
    """

    kwargs = _get_kwargs(
        status=status,
        page=page,
        take=take,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    status: ListPollsStatus | Unset = "OPEN",
    page: int | Unset = 1,
    take: int | Unset = 20,
) -> Error400 | Error429 | Error500 | ListPollsResponse200 | None:
    """List polls

     Open polls (newest first) or closed ones (most recently closed first). Public; with a session the
    reader's own
    vote is included and the counts of polls they voted on are shown.

    Args:
        status (ListPollsStatus | Unset):  Default: 'OPEN'.
        page (int | Unset):  Default: 1.
        take (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error400 | Error429 | Error500 | ListPollsResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            status=status,
            page=page,
            take=take,
        )
    ).parsed
