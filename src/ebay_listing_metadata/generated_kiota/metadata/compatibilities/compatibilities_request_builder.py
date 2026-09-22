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
    from .get_compatibilities_by_specification.get_compatibilities_by_specification_request_builder import Get_compatibilities_by_specificationRequestBuilder
    from .get_compatibility_property_names.get_compatibility_property_names_request_builder import Get_compatibility_property_namesRequestBuilder
    from .get_compatibility_property_values.get_compatibility_property_values_request_builder import Get_compatibility_property_valuesRequestBuilder
    from .get_multi_compatibility_property_values.get_multi_compatibility_property_values_request_builder import Get_multi_compatibility_property_valuesRequestBuilder
    from .get_product_compatibilities.get_product_compatibilities_request_builder import Get_product_compatibilitiesRequestBuilder

class CompatibilitiesRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /compatibilities
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new CompatibilitiesRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/compatibilities", path_parameters)
    
    @property
    def get_compatibilities_by_specification(self) -> Get_compatibilities_by_specificationRequestBuilder:
        """
        The get_compatibilities_by_specification property
        """
        from .get_compatibilities_by_specification.get_compatibilities_by_specification_request_builder import Get_compatibilities_by_specificationRequestBuilder

        return Get_compatibilities_by_specificationRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def get_compatibility_property_names(self) -> Get_compatibility_property_namesRequestBuilder:
        """
        The get_compatibility_property_names property
        """
        from .get_compatibility_property_names.get_compatibility_property_names_request_builder import Get_compatibility_property_namesRequestBuilder

        return Get_compatibility_property_namesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def get_compatibility_property_values(self) -> Get_compatibility_property_valuesRequestBuilder:
        """
        The get_compatibility_property_values property
        """
        from .get_compatibility_property_values.get_compatibility_property_values_request_builder import Get_compatibility_property_valuesRequestBuilder

        return Get_compatibility_property_valuesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def get_multi_compatibility_property_values(self) -> Get_multi_compatibility_property_valuesRequestBuilder:
        """
        The get_multi_compatibility_property_values property
        """
        from .get_multi_compatibility_property_values.get_multi_compatibility_property_values_request_builder import Get_multi_compatibility_property_valuesRequestBuilder

        return Get_multi_compatibility_property_valuesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def get_product_compatibilities(self) -> Get_product_compatibilitiesRequestBuilder:
        """
        The get_product_compatibilities property
        """
        from .get_product_compatibilities.get_product_compatibilities_request_builder import Get_product_compatibilitiesRequestBuilder

        return Get_product_compatibilitiesRequestBuilder(self.request_adapter, self.path_parameters)
    

