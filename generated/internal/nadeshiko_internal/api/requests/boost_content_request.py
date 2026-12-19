from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.content_request import ContentRequest
from ...models.error_400 import Error400
from ...models.error_401 import Error401
from ...models.error_403 import Error403
from ...models.error_404 import Error404
from ...models.error_409 import Error409
from ...models.error_429 import Error429
from ...models.error_500 import Error500
from ...types import Response


def _get_kwargs(
    request_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/requests/{request_id}/boost".format(
            request_id=quote(str(request_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    ContentRequest
    | Error400
    | Error401
    | Error403
    | Error404
    | Error409
    | Error429
    | Error500
    | None
):
    if response.status_code == 200:
        response_200 = ContentRequest.from_dict(response.json())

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

    if response.status_code == 409:
        response_409 = Error409.from_dict(response.json())

        return response_409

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
) -> Response[
    ContentRequest | Error400 | Error401 | Error403 | Error404 | Error409 | Error429 | Error500
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    request_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[
    ContentRequest | Error400 | Error401 | Error403 | Error404 | Error409 | Error429 | Error500
]:
    """Boost a request (patrons)

     Spends one of this month's boosts on an active request. A boost counts as five votes, is permanent
    and can be
    given once per account and request per UTC calendar month. Boosts from different months accumulate.
    Patrons get boosts each calendar month (UTC) by Patreon tier.

    Args:
        request_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContentRequest | Error400 | Error401 | Error403 | Error404 | Error409 | Error429 | Error500]
    """

    kwargs = _get_kwargs(
        request_id=request_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    request_id: UUID,
    *,
    client: AuthenticatedClient,
) -> (
    ContentRequest
    | Error400
    | Error401
    | Error403
    | Error404
    | Error409
    | Error429
    | Error500
    | None
):
    """Boost a request (patrons)

     Spends one of this month's boosts on an active request. A boost counts as five votes, is permanent
    and can be
    given once per account and request per UTC calendar month. Boosts from different months accumulate.
    Patrons get boosts each calendar month (UTC) by Patreon tier.

    Args:
        request_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContentRequest | Error400 | Error401 | Error403 | Error404 | Error409 | Error429 | Error500
    """

    return sync_detailed(
        request_id=request_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    request_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[
    ContentRequest | Error400 | Error401 | Error403 | Error404 | Error409 | Error429 | Error500
]:
    """Boost a request (patrons)

     Spends one of this month's boosts on an active request. A boost counts as five votes, is permanent
    and can be
    given once per account and request per UTC calendar month. Boosts from different months accumulate.
    Patrons get boosts each calendar month (UTC) by Patreon tier.

    Args:
        request_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContentRequest | Error400 | Error401 | Error403 | Error404 | Error409 | Error429 | Error500]
    """

    kwargs = _get_kwargs(
        request_id=request_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    request_id: UUID,
    *,
    client: AuthenticatedClient,
) -> (
    ContentRequest
    | Error400
    | Error401
    | Error403
    | Error404
    | Error409
    | Error429
    | Error500
    | None
):
    """Boost a request (patrons)

     Spends one of this month's boosts on an active request. A boost counts as five votes, is permanent
    and can be
    given once per account and request per UTC calendar month. Boosts from different months accumulate.
    Patrons get boosts each calendar month (UTC) by Patreon tier.

    Args:
        request_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContentRequest | Error400 | Error401 | Error403 | Error404 | Error409 | Error429 | Error500
    """

    return (
        await asyncio_detailed(
            request_id=request_id,
            client=client,
        )
    ).parsed
