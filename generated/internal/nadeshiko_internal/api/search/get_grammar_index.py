from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_403 import Error403
from ...models.error_429 import Error429
from ...models.error_500 import Error500
from ...models.get_grammar_index_level import GetGrammarIndexLevel
from ...models.get_grammar_index_response_200 import GetGrammarIndexResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    level: GetGrammarIndexLevel | Unset = "N5",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_level: str | Unset = UNSET
    if not isinstance(level, Unset):
        json_level = level

    params["level"] = json_level

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/grammar",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error403 | Error429 | Error500 | GetGrammarIndexResponse200 | None:
    if response.status_code == 200:
        response_200 = GetGrammarIndexResponse200.from_dict(response.json())

        return response_200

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
) -> Response[Error403 | Error429 | Error500 | GetGrammarIndexResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    level: GetGrammarIndexLevel | Unset = "N5",
) -> Response[Error403 | Error429 | Error500 | GetGrammarIndexResponse200]:
    """One JLPT level's grammar lessons, for our own server only

     The grammar index page (task 57): a level's units in study order, each with
    its lessons (pattern, meaning) and how many served sentences each matches,
    plus how many lessons every level has. Called by the frontend server, which
    caches it.

    Args:
        level (GetGrammarIndexLevel | Unset):  Default: 'N5'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error403 | Error429 | Error500 | GetGrammarIndexResponse200]
    """

    kwargs = _get_kwargs(
        level=level,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    level: GetGrammarIndexLevel | Unset = "N5",
) -> Error403 | Error429 | Error500 | GetGrammarIndexResponse200 | None:
    """One JLPT level's grammar lessons, for our own server only

     The grammar index page (task 57): a level's units in study order, each with
    its lessons (pattern, meaning) and how many served sentences each matches,
    plus how many lessons every level has. Called by the frontend server, which
    caches it.

    Args:
        level (GetGrammarIndexLevel | Unset):  Default: 'N5'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error403 | Error429 | Error500 | GetGrammarIndexResponse200
    """

    return sync_detailed(
        client=client,
        level=level,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    level: GetGrammarIndexLevel | Unset = "N5",
) -> Response[Error403 | Error429 | Error500 | GetGrammarIndexResponse200]:
    """One JLPT level's grammar lessons, for our own server only

     The grammar index page (task 57): a level's units in study order, each with
    its lessons (pattern, meaning) and how many served sentences each matches,
    plus how many lessons every level has. Called by the frontend server, which
    caches it.

    Args:
        level (GetGrammarIndexLevel | Unset):  Default: 'N5'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error403 | Error429 | Error500 | GetGrammarIndexResponse200]
    """

    kwargs = _get_kwargs(
        level=level,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    level: GetGrammarIndexLevel | Unset = "N5",
) -> Error403 | Error429 | Error500 | GetGrammarIndexResponse200 | None:
    """One JLPT level's grammar lessons, for our own server only

     The grammar index page (task 57): a level's units in study order, each with
    its lessons (pattern, meaning) and how many served sentences each matches,
    plus how many lessons every level has. Called by the frontend server, which
    caches it.

    Args:
        level (GetGrammarIndexLevel | Unset):  Default: 'N5'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error403 | Error429 | Error500 | GetGrammarIndexResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            level=level,
        )
    ).parsed
