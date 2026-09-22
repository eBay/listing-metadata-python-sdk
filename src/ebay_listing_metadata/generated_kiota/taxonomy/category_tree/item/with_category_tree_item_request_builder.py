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

from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.base_request_configuration import RequestConfiguration
from kiota_abstractions.default_query_parameters import QueryParameters
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.method import Method
from kiota_abstractions.request_adapter import RequestAdapter
from kiota_abstractions.request_information import RequestInformation
from kiota_abstractions.request_option import RequestOption
from kiota_abstractions.serialization import Parsable, ParsableFactory
from typing import Any, Optional, TYPE_CHECKING, Union
from warnings import warn

if TYPE_CHECKING:
    from ...models.category_tree import CategoryTree
    from ...models.error import Error
    from .fetch_item_aspects.fetch_item_aspects_request_builder import Fetch_item_aspectsRequestBuilder
    from .get_category_subtree.get_category_subtree_request_builder import Get_category_subtreeRequestBuilder
    from .get_category_suggestions.get_category_suggestions_request_builder import Get_category_suggestionsRequestBuilder
    from .get_compatibility_properties.get_compatibility_properties_request_builder import Get_compatibility_propertiesRequestBuilder
    from .get_compatibility_property_values.get_compatibility_property_values_request_builder import Get_compatibility_property_valuesRequestBuilder
    from .get_expired_categories.get_expired_categories_request_builder import Get_expired_categoriesRequestBuilder
    from .get_item_aspects_for_category.get_item_aspects_for_category_request_builder import Get_item_aspects_for_categoryRequestBuilder

class WithCategory_tree_ItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /category_tree/{category_tree_id}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WithCategory_tree_ItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/category_tree/{category_tree_id}", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[CategoryTree]:
        """
        This method retrieves the complete category tree that is identified by the <b>category_tree_id</b> parameter. The value of <b>category_tree_id</b> was returned by the <a href="/develop/api/sell/taxonomy_api#sell-taxonomy_api-category_tree-getdefaultcategorytreeid" >getDefaultCategoryTreeId</a> method in the <b>categoryTreeId</b> field. The response contains details of all nodes of the specified eBay category tree, as well as the eBay marketplaces that use this category tree.<br><br><span class="tablenote"> <strong>Note:</strong> This method can return a very large payload, so gzip compression is supported. To enable gzip compression, include the <code>Accept-Encoding</code> header and set its value to <code>gzip</code> as shown below: <br><br><code>Accept-Encoding: gzip</code></span>
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[CategoryTree]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        from ...models.error import Error

        error_mapping: dict[str, type[ParsableFactory]] = {
            "404": Error,
            "500": Error,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ...models.category_tree import CategoryTree

        return await self.request_adapter.send_async(request_info, CategoryTree, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        This method retrieves the complete category tree that is identified by the <b>category_tree_id</b> parameter. The value of <b>category_tree_id</b> was returned by the <a href="/develop/api/sell/taxonomy_api#sell-taxonomy_api-category_tree-getdefaultcategorytreeid" >getDefaultCategoryTreeId</a> method in the <b>categoryTreeId</b> field. The response contains details of all nodes of the specified eBay category tree, as well as the eBay marketplaces that use this category tree.<br><br><span class="tablenote"> <strong>Note:</strong> This method can return a very large payload, so gzip compression is supported. To enable gzip compression, include the <code>Accept-Encoding</code> header and set its value to <code>gzip</code> as shown below: <br><br><code>Accept-Encoding: gzip</code></span>
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> WithCategory_tree_ItemRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: WithCategory_tree_ItemRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return WithCategory_tree_ItemRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def fetch_item_aspects(self) -> Fetch_item_aspectsRequestBuilder:
        """
        The fetch_item_aspects property
        """
        from .fetch_item_aspects.fetch_item_aspects_request_builder import Fetch_item_aspectsRequestBuilder

        return Fetch_item_aspectsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def get_category_subtree(self) -> Get_category_subtreeRequestBuilder:
        """
        The get_category_subtree property
        """
        from .get_category_subtree.get_category_subtree_request_builder import Get_category_subtreeRequestBuilder

        return Get_category_subtreeRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def get_category_suggestions(self) -> Get_category_suggestionsRequestBuilder:
        """
        The get_category_suggestions property
        """
        from .get_category_suggestions.get_category_suggestions_request_builder import Get_category_suggestionsRequestBuilder

        return Get_category_suggestionsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def get_compatibility_properties(self) -> Get_compatibility_propertiesRequestBuilder:
        """
        The get_compatibility_properties property
        """
        from .get_compatibility_properties.get_compatibility_properties_request_builder import Get_compatibility_propertiesRequestBuilder

        return Get_compatibility_propertiesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def get_compatibility_property_values(self) -> Get_compatibility_property_valuesRequestBuilder:
        """
        The get_compatibility_property_values property
        """
        from .get_compatibility_property_values.get_compatibility_property_values_request_builder import Get_compatibility_property_valuesRequestBuilder

        return Get_compatibility_property_valuesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def get_expired_categories(self) -> Get_expired_categoriesRequestBuilder:
        """
        The get_expired_categories property
        """
        from .get_expired_categories.get_expired_categories_request_builder import Get_expired_categoriesRequestBuilder

        return Get_expired_categoriesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def get_item_aspects_for_category(self) -> Get_item_aspects_for_categoryRequestBuilder:
        """
        The get_item_aspects_for_category property
        """
        from .get_item_aspects_for_category.get_item_aspects_for_category_request_builder import Get_item_aspects_for_categoryRequestBuilder

        return Get_item_aspects_for_categoryRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class WithCategory_tree_ItemRequestBuilderGetRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

