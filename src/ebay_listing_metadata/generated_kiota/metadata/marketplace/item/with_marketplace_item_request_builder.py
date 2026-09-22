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
    from .get_automotive_parts_compatibility_policies.get_automotive_parts_compatibility_policies_request_builder import Get_automotive_parts_compatibility_policiesRequestBuilder
    from .get_category_policies.get_category_policies_request_builder import Get_category_policiesRequestBuilder
    from .get_classified_ad_policies.get_classified_ad_policies_request_builder import Get_classified_ad_policiesRequestBuilder
    from .get_currencies.get_currencies_request_builder import Get_currenciesRequestBuilder
    from .get_extended_producer_responsibility_policies.get_extended_producer_responsibility_policies_request_builder import Get_extended_producer_responsibility_policiesRequestBuilder
    from .get_hazardous_materials_labels.get_hazardous_materials_labels_request_builder import Get_hazardous_materials_labelsRequestBuilder
    from .get_item_condition_policies.get_item_condition_policies_request_builder import Get_item_condition_policiesRequestBuilder
    from .get_listing_structure_policies.get_listing_structure_policies_request_builder import Get_listing_structure_policiesRequestBuilder
    from .get_listing_type_policies.get_listing_type_policies_request_builder import Get_listing_type_policiesRequestBuilder
    from .get_minimum_listing_price_policies.get_minimum_listing_price_policies_request_builder import Get_minimum_listing_price_policiesRequestBuilder
    from .get_motors_listing_policies.get_motors_listing_policies_request_builder import Get_motors_listing_policiesRequestBuilder
    from .get_negotiated_price_policies.get_negotiated_price_policies_request_builder import Get_negotiated_price_policiesRequestBuilder
    from .get_product_safety_labels.get_product_safety_labels_request_builder import Get_product_safety_labelsRequestBuilder
    from .get_regulatory_policies.get_regulatory_policies_request_builder import Get_regulatory_policiesRequestBuilder
    from .get_return_policies.get_return_policies_request_builder import Get_return_policiesRequestBuilder
    from .get_shipping_policies.get_shipping_policies_request_builder import Get_shipping_policiesRequestBuilder
    from .get_site_visibility_policies.get_site_visibility_policies_request_builder import Get_site_visibility_policiesRequestBuilder

class WithMarketplace_ItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /marketplace/{marketplace_id}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WithMarketplace_ItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/marketplace/{marketplace_id}", path_parameters)
    
    @property
    def get_automotive_parts_compatibility_policies(self) -> Get_automotive_parts_compatibility_policiesRequestBuilder:
        """
        The get_automotive_parts_compatibility_policies property
        """
        from .get_automotive_parts_compatibility_policies.get_automotive_parts_compatibility_policies_request_builder import Get_automotive_parts_compatibility_policiesRequestBuilder

        return Get_automotive_parts_compatibility_policiesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def get_category_policies(self) -> Get_category_policiesRequestBuilder:
        """
        The get_category_policies property
        """
        from .get_category_policies.get_category_policies_request_builder import Get_category_policiesRequestBuilder

        return Get_category_policiesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def get_classified_ad_policies(self) -> Get_classified_ad_policiesRequestBuilder:
        """
        The get_classified_ad_policies property
        """
        from .get_classified_ad_policies.get_classified_ad_policies_request_builder import Get_classified_ad_policiesRequestBuilder

        return Get_classified_ad_policiesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def get_currencies(self) -> Get_currenciesRequestBuilder:
        """
        The get_currencies property
        """
        from .get_currencies.get_currencies_request_builder import Get_currenciesRequestBuilder

        return Get_currenciesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def get_extended_producer_responsibility_policies(self) -> Get_extended_producer_responsibility_policiesRequestBuilder:
        """
        The get_extended_producer_responsibility_policies property
        """
        from .get_extended_producer_responsibility_policies.get_extended_producer_responsibility_policies_request_builder import Get_extended_producer_responsibility_policiesRequestBuilder

        return Get_extended_producer_responsibility_policiesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def get_hazardous_materials_labels(self) -> Get_hazardous_materials_labelsRequestBuilder:
        """
        The get_hazardous_materials_labels property
        """
        from .get_hazardous_materials_labels.get_hazardous_materials_labels_request_builder import Get_hazardous_materials_labelsRequestBuilder

        return Get_hazardous_materials_labelsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def get_item_condition_policies(self) -> Get_item_condition_policiesRequestBuilder:
        """
        The get_item_condition_policies property
        """
        from .get_item_condition_policies.get_item_condition_policies_request_builder import Get_item_condition_policiesRequestBuilder

        return Get_item_condition_policiesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def get_listing_structure_policies(self) -> Get_listing_structure_policiesRequestBuilder:
        """
        The get_listing_structure_policies property
        """
        from .get_listing_structure_policies.get_listing_structure_policies_request_builder import Get_listing_structure_policiesRequestBuilder

        return Get_listing_structure_policiesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def get_listing_type_policies(self) -> Get_listing_type_policiesRequestBuilder:
        """
        The get_listing_type_policies property
        """
        from .get_listing_type_policies.get_listing_type_policies_request_builder import Get_listing_type_policiesRequestBuilder

        return Get_listing_type_policiesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def get_minimum_listing_price_policies(self) -> Get_minimum_listing_price_policiesRequestBuilder:
        """
        The get_minimum_listing_price_policies property
        """
        from .get_minimum_listing_price_policies.get_minimum_listing_price_policies_request_builder import Get_minimum_listing_price_policiesRequestBuilder

        return Get_minimum_listing_price_policiesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def get_motors_listing_policies(self) -> Get_motors_listing_policiesRequestBuilder:
        """
        The get_motors_listing_policies property
        """
        from .get_motors_listing_policies.get_motors_listing_policies_request_builder import Get_motors_listing_policiesRequestBuilder

        return Get_motors_listing_policiesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def get_negotiated_price_policies(self) -> Get_negotiated_price_policiesRequestBuilder:
        """
        The get_negotiated_price_policies property
        """
        from .get_negotiated_price_policies.get_negotiated_price_policies_request_builder import Get_negotiated_price_policiesRequestBuilder

        return Get_negotiated_price_policiesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def get_product_safety_labels(self) -> Get_product_safety_labelsRequestBuilder:
        """
        The get_product_safety_labels property
        """
        from .get_product_safety_labels.get_product_safety_labels_request_builder import Get_product_safety_labelsRequestBuilder

        return Get_product_safety_labelsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def get_regulatory_policies(self) -> Get_regulatory_policiesRequestBuilder:
        """
        The get_regulatory_policies property
        """
        from .get_regulatory_policies.get_regulatory_policies_request_builder import Get_regulatory_policiesRequestBuilder

        return Get_regulatory_policiesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def get_return_policies(self) -> Get_return_policiesRequestBuilder:
        """
        The get_return_policies property
        """
        from .get_return_policies.get_return_policies_request_builder import Get_return_policiesRequestBuilder

        return Get_return_policiesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def get_shipping_policies(self) -> Get_shipping_policiesRequestBuilder:
        """
        The get_shipping_policies property
        """
        from .get_shipping_policies.get_shipping_policies_request_builder import Get_shipping_policiesRequestBuilder

        return Get_shipping_policiesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def get_site_visibility_policies(self) -> Get_site_visibility_policiesRequestBuilder:
        """
        The get_site_visibility_policies property
        """
        from .get_site_visibility_policies.get_site_visibility_policies_request_builder import Get_site_visibility_policiesRequestBuilder

        return Get_site_visibility_policiesRequestBuilder(self.request_adapter, self.path_parameters)
    

