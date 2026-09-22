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
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .item.with_category_tree_item_request_builder import WithCategory_tree_ItemRequestBuilder

class Category_treeRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /category_tree
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new Category_treeRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/category_tree", path_parameters)
    
    def by_category_tree_id(self,category_tree_id: str) -> WithCategory_tree_ItemRequestBuilder:
        """
        Gets an item from the ebay_listing_metadata.generated_kiota.taxonomy.category_tree.item collection
        param category_tree_id: The unique identifier of the eBay category tree. The category tree ID for an eBay marketplace can be retrieved using the <a href="/develop/api/sell/taxonomy_api#sell-taxonomy_api-category_tree-getdefaultcategorytreeid" >getDefaultCategoryTreeId</a> method.
        Returns: WithCategory_tree_ItemRequestBuilder
        """
        if category_tree_id is None:
            raise TypeError("category_tree_id cannot be null.")
        from .item.with_category_tree_item_request_builder import WithCategory_tree_ItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["category_tree_id"] = category_tree_id
        return WithCategory_tree_ItemRequestBuilder(self.request_adapter, url_tpl_params)
    

