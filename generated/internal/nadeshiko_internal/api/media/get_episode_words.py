from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_403 import Error403
from ...models.error_404 import Error404
from ...models.error_503 import Error503
from ...models.get_episode_words_locale import GetEpisodeWordsLocale
from ...models.get_episode_words_response_200 import GetEpisodeWordsResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    media_public_id: str,
    episode_number: int,
    *,
    locale: GetEpisodeWordsLocale | Unset = "en",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_locale: str | Unset = UNSET
    if not isinstance(locale, Unset):
        json_locale = locale

    params["locale"] = json_locale

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/media/{media_public_id}/episodes/{episode_number}/words".format(
            media_public_id=quote(str(media_public_id), safe=""),
            episode_number=quote(str(episode_number), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error403 | Error404 | Error503 | GetEpisodeWordsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetEpisodeWordsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 403:
        response_403 = Error403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Error404.from_dict(response.json())

        return response_404

    if response.status_code == 503:
        response_503 = Error503.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error403 | Error404 | Error503 | GetEpisodeWordsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    media_public_id: str,
    episode_number: int,
    *,
    client: AuthenticatedClient | Client,
    locale: GetEpisodeWordsLocale | Unset = "en",
) -> Response[Error403 | Error404 | Error503 | GetEpisodeWordsResponse200]:
    """One episode's words with where they are said, for our own server only

     Preparing an episode before watching it (task 72): every word of the episode
    with its usual spelling, reading, furigana, a short meaning, its rank in our
    corpus, how many segments say it and when, up to three segments that show it
    best, and where else in the title it is said. Most frequent in the episode
    first. The same for every reader; the frontend server caches it.

    Args:
        media_public_id (str):
        episode_number (int):
        locale (GetEpisodeWordsLocale | Unset):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error403 | Error404 | Error503 | GetEpisodeWordsResponse200]
    """

    kwargs = _get_kwargs(
        media_public_id=media_public_id,
        episode_number=episode_number,
        locale=locale,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    media_public_id: str,
    episode_number: int,
    *,
    client: AuthenticatedClient | Client,
    locale: GetEpisodeWordsLocale | Unset = "en",
) -> Error403 | Error404 | Error503 | GetEpisodeWordsResponse200 | None:
    """One episode's words with where they are said, for our own server only

     Preparing an episode before watching it (task 72): every word of the episode
    with its usual spelling, reading, furigana, a short meaning, its rank in our
    corpus, how many segments say it and when, up to three segments that show it
    best, and where else in the title it is said. Most frequent in the episode
    first. The same for every reader; the frontend server caches it.

    Args:
        media_public_id (str):
        episode_number (int):
        locale (GetEpisodeWordsLocale | Unset):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error403 | Error404 | Error503 | GetEpisodeWordsResponse200
    """

    return sync_detailed(
        media_public_id=media_public_id,
        episode_number=episode_number,
        client=client,
        locale=locale,
    ).parsed


async def asyncio_detailed(
    media_public_id: str,
    episode_number: int,
    *,
    client: AuthenticatedClient | Client,
    locale: GetEpisodeWordsLocale | Unset = "en",
) -> Response[Error403 | Error404 | Error503 | GetEpisodeWordsResponse200]:
    """One episode's words with where they are said, for our own server only

     Preparing an episode before watching it (task 72): every word of the episode
    with its usual spelling, reading, furigana, a short meaning, its rank in our
    corpus, how many segments say it and when, up to three segments that show it
    best, and where else in the title it is said. Most frequent in the episode
    first. The same for every reader; the frontend server caches it.

    Args:
        media_public_id (str):
        episode_number (int):
        locale (GetEpisodeWordsLocale | Unset):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error403 | Error404 | Error503 | GetEpisodeWordsResponse200]
    """

    kwargs = _get_kwargs(
        media_public_id=media_public_id,
        episode_number=episode_number,
        locale=locale,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    media_public_id: str,
    episode_number: int,
    *,
    client: AuthenticatedClient | Client,
    locale: GetEpisodeWordsLocale | Unset = "en",
) -> Error403 | Error404 | Error503 | GetEpisodeWordsResponse200 | None:
    """One episode's words with where they are said, for our own server only

     Preparing an episode before watching it (task 72): every word of the episode
    with its usual spelling, reading, furigana, a short meaning, its rank in our
    corpus, how many segments say it and when, up to three segments that show it
    best, and where else in the title it is said. Most frequent in the episode
    first. The same for every reader; the frontend server caches it.

    Args:
        media_public_id (str):
        episode_number (int):
        locale (GetEpisodeWordsLocale | Unset):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error403 | Error404 | Error503 | GetEpisodeWordsResponse200
    """

    return (
        await asyncio_detailed(
            media_public_id=media_public_id,
            episode_number=episode_number,
            client=client,
            locale=locale,
        )
    ).parsed
