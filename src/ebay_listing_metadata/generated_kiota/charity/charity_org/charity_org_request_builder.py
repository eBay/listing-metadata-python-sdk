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
    from ..models.charity_search_response import CharitySearchResponse
    from .item.with_charity_org_item_request_builder import WithCharity_org_ItemRequestBuilder

class Charity_orgRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /charity_org
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new Charity_orgRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/charity_org{?limit*,offset*,q*,registration_ids*}", path_parameters)
    
    def by_charity_org_id(self,charity_org_id: str) -> WithCharity_org_ItemRequestBuilder:
        """
        Gets an item from the ebay_listing_metadata.generated_kiota.charity.charity_org.item collection
        param charity_org_id: The unique ID of the charitable organization.
        Returns: WithCharity_org_ItemRequestBuilder
        """
        if charity_org_id is None:
            raise TypeError("charity_org_id cannot be null.")
        from .item.with_charity_org_item_request_builder import WithCharity_org_ItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["charity_org_id"] = charity_org_id
        return WithCharity_org_ItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[Charity_orgRequestBuilderGetQueryParameters]] = None) -> Optional[CharitySearchResponse]:
        """
        This call is used to search for supported charitable organizations. It allows users to search for a specific charitable organization, or for multiple charitable organizations, from a particular charitable domain and/or geographical region, or by using search criteria.<br /><br />The call returns paginated search results containing the charitable organizations that match the specified criteria.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[CharitySearchResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ..models.charity_search_response import CharitySearchResponse

        return await self.request_adapter.send_async(request_info, CharitySearchResponse, None)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[Charity_orgRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        This call is used to search for supported charitable organizations. It allows users to search for a specific charitable organization, or for multiple charitable organizations, from a particular charitable domain and/or geographical region, or by using search criteria.<br /><br />The call returns paginated search results containing the charitable organizations that match the specified criteria.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> Charity_orgRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: Charity_orgRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return Charity_orgRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class Charity_orgRequestBuilderGetQueryParameters():
        """
        This call is used to search for supported charitable organizations. It allows users to search for a specific charitable organization, or for multiple charitable organizations, from a particular charitable domain and/or geographical region, or by using search criteria.<br /><br />The call returns paginated search results containing the charitable organizations that match the specified criteria.
        """
        # The number of items, from the result set, returned in a single page.<br /><br /><b>Valid Values:</b> <code>1-100</code><br /><br /><b>Default:</b> <code>20</code>
        limit: Optional[str] = None

        # The number of items that will be skipped in the result set. This is used with the <b>limit</b> field to control the pagination of the output.<br /><br />For example, if the <b>offset</b> is set to <code>0</code> and the <b>limit</b> is set to <code>10</code>, the method will retrieve items 1 through 10 from the list of items returned. If the <b>offset</b> is set to <code>10</code> and the <b>limit</b> is set to <code>10</code>, the method will retrieve items 11 through 20 from the list of items returned.<br /><br /><b>Valid Values:</b> <code>0-10,000</code><br /><br /><b>Default:</b> <code>0</code>
        offset: Optional[str] = None

        # A query string that matches the keywords in name, mission statement, or description.
        q: Optional[str] = None

        # A comma-separated list of charitable organization registration IDs.<br /><br /><span class="tablenote"><b>Note: </b>Do not specify this parameter for query-based searches. Specify either the <b>q</b> or <b>registration_ids</b> parameter, but not both.</span><br /><br /><b>Maximum Limit:</b> <code>20</code>
        registration_ids: Optional[str] = None

    
    @dataclass
    class Charity_orgRequestBuilderGetRequestConfiguration(RequestConfiguration[Charity_orgRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

