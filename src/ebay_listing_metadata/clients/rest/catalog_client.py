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
"""Typed Catalog REST wrapper.

One method per operationId, delegating to the generated Kiota
`CatalogApiClient`.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Optional

from ...configuration.listing_metadata_configuration import ListingMetadataConfiguration
from ...configuration.request_options import RequestOptions
from ...generated_kiota.catalog.catalog_api_client import CatalogApiClient
from ...generated_kiota.catalog.product_summary.search.search_request_builder import (
    SearchRequestBuilder,
)
from ._kiota_rest_support import KiotaRestClient

if TYPE_CHECKING:
    from ...generated_kiota.catalog.models.product import Product
    from ...generated_kiota.catalog.models.product_search_response import (
        ProductSearchResponse,
    )

class CatalogClient(KiotaRestClient):
    def __init__(self, kiota: CatalogApiClient, config: ListingMetadataConfiguration) -> None:
        super().__init__(config)
        self._kiota = kiota

    async def get_product(
        self,
        epid: str,
        *,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["Product"]:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.product.by_epid(epid).get(request_configuration=config),
        )

    async def search(
        self,
        *,
        aspect_filter: Optional[str] = None,
        category_ids: Optional[str] = None,
        fieldgroups: Optional[str] = None,
        gtin: Optional[str] = None,
        limit: Optional[str] = None,
        mpn: Optional[str] = None,
        offset: Optional[str] = None,
        q: Optional[str] = None,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ProductSearchResponse"]:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        query_parameters = SearchRequestBuilder.SearchRequestBuilderGetQueryParameters(aspect_filter=aspect_filter, category_ids=category_ids, fieldgroups=fieldgroups, gtin=gtin, limit=limit, mpn=mpn, offset=offset, q=q)
        config = self._request_configuration(request_options, query_parameters=query_parameters, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.product_summary.search.get(request_configuration=config),
        )

