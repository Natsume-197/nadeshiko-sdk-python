from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_403 import Error403
from ...models.error_404 import Error404
from ...models.error_429 import Error429
from ...models.error_500 import Error500
from ...models.get_grammar_lesson_response_200 import GetGrammarLessonResponse200
from ...types import Response


def _get_kwargs(
    slug: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/grammar/{slug}".format(
            slug=quote(str(slug), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error403 | Error404 | Error429 | Error500 | GetGrammarLessonResponse200 | None:
    if response.status_code == 200:
        response_200 = GetGrammarLessonResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 403:
        response_403 = Error403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Error404.from_dict(response.json())

        return response_404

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
) -> Response[Error403 | Error404 | Error429 | Error500 | GetGrammarLessonResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    slug: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error403 | Error404 | Error429 | Error500 | GetGrammarLessonResponse200]:
    """One grammar lesson with its sentences, for our own server only

     A grammar point's lesson (task 57): its text (English for now), its place in
    its unit and level, and real sentences its rule matched, each with the span
    of the grammar: one per structure row and usage example (by slot) and up to
    nine scenes. Only safe sentences with a scene are chosen. Called by the
    frontend server, which caches it.

    Args:
        slug (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error403 | Error404 | Error429 | Error500 | GetGrammarLessonResponse200]
    """

    kwargs = _get_kwargs(
        slug=slug,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    slug: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error403 | Error404 | Error429 | Error500 | GetGrammarLessonResponse200 | None:
    """One grammar lesson with its sentences, for our own server only

     A grammar point's lesson (task 57): its text (English for now), its place in
    its unit and level, and real sentences its rule matched, each with the span
    of the grammar: one per structure row and usage example (by slot) and up to
    nine scenes. Only safe sentences with a scene are chosen. Called by the
    frontend server, which caches it.

    Args:
        slug (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error403 | Error404 | Error429 | Error500 | GetGrammarLessonResponse200
    """

    return sync_detailed(
        slug=slug,
        client=client,
    ).parsed


async def asyncio_detailed(
    slug: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error403 | Error404 | Error429 | Error500 | GetGrammarLessonResponse200]:
    """One grammar lesson with its sentences, for our own server only

     A grammar point's lesson (task 57): its text (English for now), its place in
    its unit and level, and real sentences its rule matched, each with the span
    of the grammar: one per structure row and usage example (by slot) and up to
    nine scenes. Only safe sentences with a scene are chosen. Called by the
    frontend server, which caches it.

    Args:
        slug (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error403 | Error404 | Error429 | Error500 | GetGrammarLessonResponse200]
    """

    kwargs = _get_kwargs(
        slug=slug,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    slug: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error403 | Error404 | Error429 | Error500 | GetGrammarLessonResponse200 | None:
    """One grammar lesson with its sentences, for our own server only

     A grammar point's lesson (task 57): its text (English for now), its place in
    its unit and level, and real sentences its rule matched, each with the span
    of the grammar: one per structure row and usage example (by slot) and up to
    nine scenes. Only safe sentences with a scene are chosen. Called by the
    frontend server, which caches it.

    Args:
        slug (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error403 | Error404 | Error429 | Error500 | GetGrammarLessonResponse200
    """

    return (
        await asyncio_detailed(
            slug=slug,
            client=client,
        )
    ).parsed
