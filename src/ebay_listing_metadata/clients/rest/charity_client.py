# Copyright 2026 eBay Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""Typed Charity REST wrapper.

One method per operationId, delegating to the generated Kiota
`CharityApiClient`.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Optional

from ...configuration.listing_metadata_configuration import ListingMetadataConfiguration
from ...configuration.request_options import RequestOptions
from ...generated_kiota.charity.charity_api_client import CharityApiClient
from ...generated_kiota.charity.charity_org.charity_org_request_builder import (
    Charity_orgRequestBuilder,
)
from ._kiota_rest_support import KiotaRestClient

if TYPE_CHECKING:
    from ...generated_kiota.charity.models.charity_org import CharityOrg
    from ...generated_kiota.charity.models.charity_search_response import (
        CharitySearchResponse,
    )

class CharityClient(KiotaRestClient):
    def __init__(self, kiota: CharityApiClient, config: ListingMetadataConfiguration) -> None:
        super().__init__(config)
        self._kiota = kiota

    async def get_charity_org(
        self,
        charity_org_id: str,
        *,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["CharityOrg"]:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.charity_org.by_charity_org_id(charity_org_id).get(request_configuration=config),
        )

    async def get_charity_orgs(
        self,
        *,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        q: Optional[str] = None,
        registration_ids: Optional[str] = None,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["CharitySearchResponse"]:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        query_parameters = Charity_orgRequestBuilder.Charity_orgRequestBuilderGetQueryParameters(limit=limit, offset=offset, q=q, registration_ids=registration_ids)
        config = self._request_configuration(request_options, query_parameters=query_parameters, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.charity_org.get(request_configuration=config),
        )

