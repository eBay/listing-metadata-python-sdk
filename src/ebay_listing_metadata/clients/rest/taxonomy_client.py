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
"""Typed Taxonomy REST wrapper.

One method per operationId, delegating to the generated Kiota
`TaxonomyApiClient`.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Optional

from ...configuration.listing_metadata_configuration import ListingMetadataConfiguration
from ...configuration.request_options import RequestOptions
from ...generated_kiota.taxonomy.category_tree.item.get_category_subtree.get_category_subtree_request_builder import (
    Get_category_subtreeRequestBuilder,
)
from ...generated_kiota.taxonomy.category_tree.item.get_category_suggestions.get_category_suggestions_request_builder import (
    Get_category_suggestionsRequestBuilder,
)
from ...generated_kiota.taxonomy.category_tree.item.get_compatibility_properties.get_compatibility_properties_request_builder import (
    Get_compatibility_propertiesRequestBuilder,
)
from ...generated_kiota.taxonomy.category_tree.item.get_compatibility_property_values.get_compatibility_property_values_request_builder import (
    Get_compatibility_property_valuesRequestBuilder,
)
from ...generated_kiota.taxonomy.category_tree.item.get_item_aspects_for_category.get_item_aspects_for_category_request_builder import (
    Get_item_aspects_for_categoryRequestBuilder,
)
from ...generated_kiota.taxonomy.get_default_category_tree_id.get_default_category_tree_id_request_builder import (
    Get_default_category_tree_idRequestBuilder,
)
from ...generated_kiota.taxonomy.taxonomy_api_client import TaxonomyApiClient
from ._kiota_rest_support import KiotaRestClient

if TYPE_CHECKING:
    from ...generated_kiota.taxonomy.models.aspect_metadata import AspectMetadata
    from ...generated_kiota.taxonomy.models.base_category_tree import BaseCategoryTree
    from ...generated_kiota.taxonomy.models.category_subtree import CategorySubtree
    from ...generated_kiota.taxonomy.models.category_suggestion_response import (
        CategorySuggestionResponse,
    )
    from ...generated_kiota.taxonomy.models.category_tree import CategoryTree
    from ...generated_kiota.taxonomy.models.expired_categories import ExpiredCategories
    from ...generated_kiota.taxonomy.models.get_categories_aspect_response import (
        GetCategoriesAspectResponse,
    )
    from ...generated_kiota.taxonomy.models.get_compatibility_metadata_response import (
        GetCompatibilityMetadataResponse,
    )
    from ...generated_kiota.taxonomy.models.get_compatibility_property_values_response import (
        GetCompatibilityPropertyValuesResponse,
    )

class TaxonomyClient(KiotaRestClient):
    def __init__(self, kiota: TaxonomyApiClient, config: ListingMetadataConfiguration) -> None:
        super().__init__(config)
        self._kiota = kiota

    async def fetch_item_aspects(
        self,
        category_tree_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["GetCategoriesAspectResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.category_tree.by_category_tree_id(category_tree_id).fetch_item_aspects.get(request_configuration=config),
        )

    async def get_default_category_tree_id(
        self,
        *,
        marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["BaseCategoryTree"]:
        query_parameters = Get_default_category_tree_idRequestBuilder.Get_default_category_tree_idRequestBuilderGetQueryParameters(marketplace_id=marketplace_id)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.get_default_category_tree_id.get(request_configuration=config),
        )

    async def get_category_tree(
        self,
        category_tree_id: str,
        *,
        accept_encoding: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["CategoryTree"]:
        extra_headers: dict[str, str] = {}
        if accept_encoding is not None:
            extra_headers["Accept-Encoding"] = accept_encoding
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.category_tree.by_category_tree_id(category_tree_id).get(request_configuration=config),
        )

    async def get_category_subtree(
        self,
        category_tree_id: str,
        *,
        category_id: Optional[str] = None,
        accept_encoding: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["CategorySubtree"]:
        extra_headers: dict[str, str] = {}
        if accept_encoding is not None:
            extra_headers["Accept-Encoding"] = accept_encoding
        query_parameters = Get_category_subtreeRequestBuilder.Get_category_subtreeRequestBuilderGetQueryParameters(category_id=category_id)
        config = self._request_configuration(request_options, query_parameters=query_parameters, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.category_tree.by_category_tree_id(category_tree_id).get_category_subtree.get(request_configuration=config),
        )

    async def get_category_suggestions(
        self,
        category_tree_id: str,
        *,
        q: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["CategorySuggestionResponse"]:
        query_parameters = Get_category_suggestionsRequestBuilder.Get_category_suggestionsRequestBuilderGetQueryParameters(q=q)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.category_tree.by_category_tree_id(category_tree_id).get_category_suggestions.get(request_configuration=config),
        )

    async def get_item_aspects_for_category(
        self,
        category_tree_id: str,
        *,
        category_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["AspectMetadata"]:
        query_parameters = Get_item_aspects_for_categoryRequestBuilder.Get_item_aspects_for_categoryRequestBuilderGetQueryParameters(category_id=category_id)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.category_tree.by_category_tree_id(category_tree_id).get_item_aspects_for_category.get(request_configuration=config),
        )

    async def get_compatibility_properties(
        self,
        category_tree_id: str,
        *,
        category_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["GetCompatibilityMetadataResponse"]:
        query_parameters = Get_compatibility_propertiesRequestBuilder.Get_compatibility_propertiesRequestBuilderGetQueryParameters(category_id=category_id)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.category_tree.by_category_tree_id(category_tree_id).get_compatibility_properties.get(request_configuration=config),
        )

    async def get_compatibility_property_values(
        self,
        category_tree_id: str,
        *,
        compatibility_property: Optional[str] = None,
        category_id: Optional[str] = None,
        filter: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["GetCompatibilityPropertyValuesResponse"]:
        query_parameters = Get_compatibility_property_valuesRequestBuilder.Get_compatibility_property_valuesRequestBuilderGetQueryParameters(compatibility_property=compatibility_property, category_id=category_id, filter=filter)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.category_tree.by_category_tree_id(category_tree_id).get_compatibility_property_values.get(request_configuration=config),
        )

    async def get_expired_categories(
        self,
        category_tree_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ExpiredCategories"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.category_tree.by_category_tree_id(category_tree_id).get_expired_categories.get(request_configuration=config),
        )

