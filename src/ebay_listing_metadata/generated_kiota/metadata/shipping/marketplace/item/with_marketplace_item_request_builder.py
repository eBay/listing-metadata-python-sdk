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
    from .get_exclude_shipping_locations.get_exclude_shipping_locations_request_builder import Get_exclude_shipping_locationsRequestBuilder
    from .get_handling_times.get_handling_times_request_builder import Get_handling_timesRequestBuilder
    from .get_shipping_carriers.get_shipping_carriers_request_builder import Get_shipping_carriersRequestBuilder
    from .get_shipping_locations.get_shipping_locations_request_builder import Get_shipping_locationsRequestBuilder
    from .get_shipping_services.get_shipping_services_request_builder import Get_shipping_servicesRequestBuilder

class WithMarketplace_ItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /shipping/marketplace/{marketplace_id}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WithMarketplace_ItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/shipping/marketplace/{marketplace_id}", path_parameters)
    
    @property
    def get_exclude_shipping_locations(self) -> Get_exclude_shipping_locationsRequestBuilder:
        """
        The get_exclude_shipping_locations property
        """
        from .get_exclude_shipping_locations.get_exclude_shipping_locations_request_builder import Get_exclude_shipping_locationsRequestBuilder

        return Get_exclude_shipping_locationsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def get_handling_times(self) -> Get_handling_timesRequestBuilder:
        """
        The get_handling_times property
        """
        from .get_handling_times.get_handling_times_request_builder import Get_handling_timesRequestBuilder

        return Get_handling_timesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def get_shipping_carriers(self) -> Get_shipping_carriersRequestBuilder:
        """
        The get_shipping_carriers property
        """
        from .get_shipping_carriers.get_shipping_carriers_request_builder import Get_shipping_carriersRequestBuilder

        return Get_shipping_carriersRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def get_shipping_locations(self) -> Get_shipping_locationsRequestBuilder:
        """
        The get_shipping_locations property
        """
        from .get_shipping_locations.get_shipping_locations_request_builder import Get_shipping_locationsRequestBuilder

        return Get_shipping_locationsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def get_shipping_services(self) -> Get_shipping_servicesRequestBuilder:
        """
        The get_shipping_services property
        """
        from .get_shipping_services.get_shipping_services_request_builder import Get_shipping_servicesRequestBuilder

        return Get_shipping_servicesRequestBuilder(self.request_adapter, self.path_parameters)
    

