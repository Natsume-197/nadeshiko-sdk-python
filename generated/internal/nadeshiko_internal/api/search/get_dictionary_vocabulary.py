from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_403 import Error403
from ...models.error_429 import Error429
from ...models.error_500 import Error500
from ...models.get_dictionary_vocabulary_level import (
    GetDictionaryVocabularyLevel,
)
from ...models.get_dictionary_vocabulary_locale import (
    GetDictionaryVocabularyLocale,
)
from ...models.get_dictionary_vocabulary_response_200 import GetDictionaryVocabularyResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    level: GetDictionaryVocabularyLevel | Unset = "n5",
    locale: GetDictionaryVocabularyLocale | Unset = "en",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_level: str | Unset = UNSET
    if not isinstance(level, Unset):
        json_level = level

    params["level"] = json_level

    json_locale: str | Unset = UNSET
    if not isinstance(locale, Unset):
        json_locale = locale

    params["locale"] = json_locale

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/dictionary/vocabulary",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error403 | Error429 | Error500 | GetDictionaryVocabularyResponse200 | None:
    if response.status_code == 200:
        response_200 = GetDictionaryVocabularyResponse200.from_dict(response.json())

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
) -> Response[Error403 | Error429 | Error500 | GetDictionaryVocabularyResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    level: GetDictionaryVocabularyLevel | Unset = "n5",
    locale: GetDictionaryVocabularyLocale | Unset = "en",
) -> Response[Error403 | Error429 | Error500 | GetDictionaryVocabularyResponse200]:
    """Every word of one JLPT level, for our own server only

     The vocabulary page's list: every word of a JLPT level with its usual spelling,
    reading, furigana, a short meaning and its rank in our corpus, plus how many words
    each level has. Called by the frontend server, which caches it.

    Args:
        level (GetDictionaryVocabularyLevel | Unset):  Default: 'n5'.
        locale (GetDictionaryVocabularyLocale | Unset):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error403 | Error429 | Error500 | GetDictionaryVocabularyResponse200]
    """

    kwargs = _get_kwargs(
        level=level,
        locale=locale,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    level: GetDictionaryVocabularyLevel | Unset = "n5",
    locale: GetDictionaryVocabularyLocale | Unset = "en",
) -> Error403 | Error429 | Error500 | GetDictionaryVocabularyResponse200 | None:
    """Every word of one JLPT level, for our own server only

     The vocabulary page's list: every word of a JLPT level with its usual spelling,
    reading, furigana, a short meaning and its rank in our corpus, plus how many words
    each level has. Called by the frontend server, which caches it.

    Args:
        level (GetDictionaryVocabularyLevel | Unset):  Default: 'n5'.
        locale (GetDictionaryVocabularyLocale | Unset):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error403 | Error429 | Error500 | GetDictionaryVocabularyResponse200
    """

    return sync_detailed(
        client=client,
        level=level,
        locale=locale,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    level: GetDictionaryVocabularyLevel | Unset = "n5",
    locale: GetDictionaryVocabularyLocale | Unset = "en",
) -> Response[Error403 | Error429 | Error500 | GetDictionaryVocabularyResponse200]:
    """Every word of one JLPT level, for our own server only

     The vocabulary page's list: every word of a JLPT level with its usual spelling,
    reading, furigana, a short meaning and its rank in our corpus, plus how many words
    each level has. Called by the frontend server, which caches it.

    Args:
        level (GetDictionaryVocabularyLevel | Unset):  Default: 'n5'.
        locale (GetDictionaryVocabularyLocale | Unset):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error403 | Error429 | Error500 | GetDictionaryVocabularyResponse200]
    """

    kwargs = _get_kwargs(
        level=level,
        locale=locale,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    level: GetDictionaryVocabularyLevel | Unset = "n5",
    locale: GetDictionaryVocabularyLocale | Unset = "en",
) -> Error403 | Error429 | Error500 | GetDictionaryVocabularyResponse200 | None:
    """Every word of one JLPT level, for our own server only

     The vocabulary page's list: every word of a JLPT level with its usual spelling,
    reading, furigana, a short meaning and its rank in our corpus, plus how many words
    each level has. Called by the frontend server, which caches it.

    Args:
        level (GetDictionaryVocabularyLevel | Unset):  Default: 'n5'.
        locale (GetDictionaryVocabularyLocale | Unset):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error403 | Error429 | Error500 | GetDictionaryVocabularyResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            level=level,
            locale=locale,
        )
    ).parsed
