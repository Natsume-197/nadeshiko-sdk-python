from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_401 import Error401
from ...models.error_403 import Error403
from ...models.error_429 import Error429
from ...models.error_500 import Error500
from ...models.get_admin_users_with_providers_order import (
    GetAdminUsersWithProvidersOrder,
)
from ...models.get_admin_users_with_providers_response_200 import (
    GetAdminUsersWithProvidersResponse200,
)
from ...models.get_admin_users_with_providers_role import (
    GetAdminUsersWithProvidersRole,
)
from ...models.get_admin_users_with_providers_segment import (
    GetAdminUsersWithProvidersSegment,
)
from ...models.get_admin_users_with_providers_sort import (
    GetAdminUsersWithProvidersSort,
)
from ...models.get_admin_users_with_providers_status import (
    GetAdminUsersWithProvidersStatus,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
    search: str | Unset = UNSET,
    role: GetAdminUsersWithProvidersRole | Unset = UNSET,
    status: GetAdminUsersWithProvidersStatus | Unset = UNSET,
    segment: GetAdminUsersWithProvidersSegment | Unset = UNSET,
    sort: GetAdminUsersWithProvidersSort | Unset = "createdAt",
    order: GetAdminUsersWithProvidersOrder | Unset = "desc",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["offset"] = offset

    params["search"] = search

    json_role: str | Unset = UNSET
    if not isinstance(role, Unset):
        json_role = role

    params["role"] = json_role

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    json_segment: str | Unset = UNSET
    if not isinstance(segment, Unset):
        json_segment = segment

    params["segment"] = json_segment

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort

    params["sort"] = json_sort

    json_order: str | Unset = UNSET
    if not isinstance(order, Unset):
        json_order = order

    params["order"] = json_order

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/admin/users-with-providers",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error401 | Error403 | Error429 | Error500 | GetAdminUsersWithProvidersResponse200 | None:
    if response.status_code == 200:
        response_200 = GetAdminUsersWithProvidersResponse200.from_dict(response.json())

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
) -> Response[Error401 | Error403 | Error429 | Error500 | GetAdminUsersWithProvidersResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
    search: str | Unset = UNSET,
    role: GetAdminUsersWithProvidersRole | Unset = UNSET,
    status: GetAdminUsersWithProvidersStatus | Unset = UNSET,
    segment: GetAdminUsersWithProvidersSegment | Unset = UNSET,
    sort: GetAdminUsersWithProvidersSort | Unset = "createdAt",
    order: GetAdminUsersWithProvidersOrder | Unset = "desc",
) -> Response[Error401 | Error403 | Error429 | Error500 | GetAdminUsersWithProvidersResponse200]:
    """List users with linked auth providers

     Returns active accounts together with the authentication providers linked to each one, for the admin
    dashboard.
    Uses offset pagination because the dashboard exposes page-back navigation.

    Args:
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        search (str | Unset):
        role (GetAdminUsersWithProvidersRole | Unset):
        status (GetAdminUsersWithProvidersStatus | Unset):
        segment (GetAdminUsersWithProvidersSegment | Unset):
        sort (GetAdminUsersWithProvidersSort | Unset):  Default: 'createdAt'.
        order (GetAdminUsersWithProvidersOrder | Unset):  Default: 'desc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error401 | Error403 | Error429 | Error500 | GetAdminUsersWithProvidersResponse200]
    """

    kwargs = _get_kwargs(
        limit=limit,
        offset=offset,
        search=search,
        role=role,
        status=status,
        segment=segment,
        sort=sort,
        order=order,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
    search: str | Unset = UNSET,
    role: GetAdminUsersWithProvidersRole | Unset = UNSET,
    status: GetAdminUsersWithProvidersStatus | Unset = UNSET,
    segment: GetAdminUsersWithProvidersSegment | Unset = UNSET,
    sort: GetAdminUsersWithProvidersSort | Unset = "createdAt",
    order: GetAdminUsersWithProvidersOrder | Unset = "desc",
) -> Error401 | Error403 | Error429 | Error500 | GetAdminUsersWithProvidersResponse200 | None:
    """List users with linked auth providers

     Returns active accounts together with the authentication providers linked to each one, for the admin
    dashboard.
    Uses offset pagination because the dashboard exposes page-back navigation.

    Args:
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        search (str | Unset):
        role (GetAdminUsersWithProvidersRole | Unset):
        status (GetAdminUsersWithProvidersStatus | Unset):
        segment (GetAdminUsersWithProvidersSegment | Unset):
        sort (GetAdminUsersWithProvidersSort | Unset):  Default: 'createdAt'.
        order (GetAdminUsersWithProvidersOrder | Unset):  Default: 'desc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error401 | Error403 | Error429 | Error500 | GetAdminUsersWithProvidersResponse200
    """

    return sync_detailed(
        client=client,
        limit=limit,
        offset=offset,
        search=search,
        role=role,
        status=status,
        segment=segment,
        sort=sort,
        order=order,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
    search: str | Unset = UNSET,
    role: GetAdminUsersWithProvidersRole | Unset = UNSET,
    status: GetAdminUsersWithProvidersStatus | Unset = UNSET,
    segment: GetAdminUsersWithProvidersSegment | Unset = UNSET,
    sort: GetAdminUsersWithProvidersSort | Unset = "createdAt",
    order: GetAdminUsersWithProvidersOrder | Unset = "desc",
) -> Response[Error401 | Error403 | Error429 | Error500 | GetAdminUsersWithProvidersResponse200]:
    """List users with linked auth providers

     Returns active accounts together with the authentication providers linked to each one, for the admin
    dashboard.
    Uses offset pagination because the dashboard exposes page-back navigation.

    Args:
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        search (str | Unset):
        role (GetAdminUsersWithProvidersRole | Unset):
        status (GetAdminUsersWithProvidersStatus | Unset):
        segment (GetAdminUsersWithProvidersSegment | Unset):
        sort (GetAdminUsersWithProvidersSort | Unset):  Default: 'createdAt'.
        order (GetAdminUsersWithProvidersOrder | Unset):  Default: 'desc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error401 | Error403 | Error429 | Error500 | GetAdminUsersWithProvidersResponse200]
    """

    kwargs = _get_kwargs(
        limit=limit,
        offset=offset,
        search=search,
        role=role,
        status=status,
        segment=segment,
        sort=sort,
        order=order,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
    search: str | Unset = UNSET,
    role: GetAdminUsersWithProvidersRole | Unset = UNSET,
    status: GetAdminUsersWithProvidersStatus | Unset = UNSET,
    segment: GetAdminUsersWithProvidersSegment | Unset = UNSET,
    sort: GetAdminUsersWithProvidersSort | Unset = "createdAt",
    order: GetAdminUsersWithProvidersOrder | Unset = "desc",
) -> Error401 | Error403 | Error429 | Error500 | GetAdminUsersWithProvidersResponse200 | None:
    """List users with linked auth providers

     Returns active accounts together with the authentication providers linked to each one, for the admin
    dashboard.
    Uses offset pagination because the dashboard exposes page-back navigation.

    Args:
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        search (str | Unset):
        role (GetAdminUsersWithProvidersRole | Unset):
        status (GetAdminUsersWithProvidersStatus | Unset):
        segment (GetAdminUsersWithProvidersSegment | Unset):
        sort (GetAdminUsersWithProvidersSort | Unset):  Default: 'createdAt'.
        order (GetAdminUsersWithProvidersOrder | Unset):  Default: 'desc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error401 | Error403 | Error429 | Error500 | GetAdminUsersWithProvidersResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            limit=limit,
            offset=offset,
            search=search,
            role=role,
            status=status,
            segment=segment,
            sort=sort,
            order=order,
        )
    ).parsed
