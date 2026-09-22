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
"""Main facade for the Listing Metadata SDK."""

from __future__ import annotations

import os
from typing import TypeVar

import httpx
from kiota_abstractions.authentication.base_bearer_token_authentication_provider import (
    BaseBearerTokenAuthenticationProvider,
)
from kiota_http.httpx_request_adapter import HttpxRequestAdapter

from .clients.rest.catalog_client import CatalogClient
from .clients.rest.charity_client import CharityClient
from .clients.rest.metadata_client import MetadataClient
from .clients.rest.taxonomy_client import TaxonomyClient
from .configuration.kiota_auth_provider import KiotaAuthProvider
from .configuration.listing_metadata_configuration import (
    ListingMetadataConfiguration,
)
from .generated_kiota.catalog.catalog_api_client import CatalogApiClient
from .generated_kiota.charity.charity_api_client import CharityApiClient
from .generated_kiota.metadata.metadata_api_client import MetadataApiClient
from .generated_kiota.taxonomy.taxonomy_api_client import TaxonomyApiClient

T = TypeVar("T", CatalogApiClient, CharityApiClient, MetadataApiClient, TaxonomyApiClient)


class ListingMetadataClient:
    def __init__(self, config: ListingMetadataConfiguration | None = None) -> None:
        if config is None:
            config = ListingMetadataConfiguration()
        self.configuration = config

        verify_tls = os.getenv("EBAY_QA_TLS_VERIFY", "true").lower() != "false"
        self._rest_http_client: httpx.AsyncClient = httpx.AsyncClient(
            timeout=httpx.Timeout(10.0, connect=10.0, read=30.0, write=30.0),
            limits=httpx.Limits(max_connections=100, max_keepalive_connections=20),
            verify=verify_tls,
        )

        auth = BaseBearerTokenAuthenticationProvider(KiotaAuthProvider(config))
        self.catalog = CatalogClient(
            self._create_kiota_client(CatalogApiClient, auth, config.get_catalog_base_url()), config
        )
        self.charity = CharityClient(
            self._create_kiota_client(CharityApiClient, auth, config.get_charity_base_url()), config
        )
        self.metadata = MetadataClient(
            self._create_kiota_client(MetadataApiClient, auth, config.get_metadata_base_url()), config
        )
        self.taxonomy = TaxonomyClient(
            self._create_kiota_client(TaxonomyApiClient, auth, config.get_taxonomy_base_url()), config
        )

    def _create_kiota_client(
        self,
        client_type: type[T],
        auth: BaseBearerTokenAuthenticationProvider,
        base_url: str,
    ) -> T:
        adapter = HttpxRequestAdapter(auth, base_url=base_url, http_client=self._rest_http_client)
        adapter.base_url = base_url
        client = client_type(adapter)
        client.path_parameters["base_url"] = base_url
        return client


    async def aclose(self) -> None:
        await self._rest_http_client.aclose()

    async def close(self) -> None:
        await self.aclose()

