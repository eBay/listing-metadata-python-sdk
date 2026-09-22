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
"""Typed Metadata REST wrapper.

One method per operationId, delegating to the generated Kiota
`MetadataApiClient`.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Optional

from ...configuration.listing_metadata_configuration import ListingMetadataConfiguration
from ...configuration.request_options import RequestOptions
from ...generated_kiota.metadata.marketplace.item.get_automotive_parts_compatibility_policies.get_automotive_parts_compatibility_policies_request_builder import (
    Get_automotive_parts_compatibility_policiesRequestBuilder,
)
from ...generated_kiota.metadata.marketplace.item.get_category_policies.get_category_policies_request_builder import (
    Get_category_policiesRequestBuilder,
)
from ...generated_kiota.metadata.marketplace.item.get_classified_ad_policies.get_classified_ad_policies_request_builder import (
    Get_classified_ad_policiesRequestBuilder,
)
from ...generated_kiota.metadata.marketplace.item.get_extended_producer_responsibility_policies.get_extended_producer_responsibility_policies_request_builder import (
    Get_extended_producer_responsibility_policiesRequestBuilder,
)
from ...generated_kiota.metadata.marketplace.item.get_item_condition_policies.get_item_condition_policies_request_builder import (
    Get_item_condition_policiesRequestBuilder,
)
from ...generated_kiota.metadata.marketplace.item.get_listing_structure_policies.get_listing_structure_policies_request_builder import (
    Get_listing_structure_policiesRequestBuilder,
)
from ...generated_kiota.metadata.marketplace.item.get_listing_type_policies.get_listing_type_policies_request_builder import (
    Get_listing_type_policiesRequestBuilder,
)
from ...generated_kiota.metadata.marketplace.item.get_motors_listing_policies.get_motors_listing_policies_request_builder import (
    Get_motors_listing_policiesRequestBuilder,
)
from ...generated_kiota.metadata.marketplace.item.get_negotiated_price_policies.get_negotiated_price_policies_request_builder import (
    Get_negotiated_price_policiesRequestBuilder,
)
from ...generated_kiota.metadata.marketplace.item.get_regulatory_policies.get_regulatory_policies_request_builder import (
    Get_regulatory_policiesRequestBuilder,
)
from ...generated_kiota.metadata.marketplace.item.get_return_policies.get_return_policies_request_builder import (
    Get_return_policiesRequestBuilder,
)
from ...generated_kiota.metadata.marketplace.item.get_shipping_policies.get_shipping_policies_request_builder import (
    Get_shipping_policiesRequestBuilder,
)
from ...generated_kiota.metadata.marketplace.item.get_site_visibility_policies.get_site_visibility_policies_request_builder import (
    Get_site_visibility_policiesRequestBuilder,
)
from ...generated_kiota.metadata.metadata_api_client import MetadataApiClient
from ._kiota_rest_support import KiotaRestClient

if TYPE_CHECKING:
    from ...generated_kiota.metadata.models.automotive_parts_compatibility_policy_response import (
        AutomotivePartsCompatibilityPolicyResponse,
    )
    from ...generated_kiota.metadata.models.category_policy_response import (
        CategoryPolicyResponse,
    )
    from ...generated_kiota.metadata.models.classified_ad_policy_response import (
        ClassifiedAdPolicyResponse,
    )
    from ...generated_kiota.metadata.models.extended_producer_responsibility_policy_response import (
        ExtendedProducerResponsibilityPolicyResponse,
    )
    from ...generated_kiota.metadata.models.get_currencies_response import (
        GetCurrenciesResponse,
    )
    from ...generated_kiota.metadata.models.get_minimum_listing_price_policies_response import (
        GetMinimumListingPricePoliciesResponse,
    )
    from ...generated_kiota.metadata.models.hazardous_material_details_response import (
        HazardousMaterialDetailsResponse,
    )
    from ...generated_kiota.metadata.models.item_condition_policy_response import (
        ItemConditionPolicyResponse,
    )
    from ...generated_kiota.metadata.models.listing_structure_policy_response import (
        ListingStructurePolicyResponse,
    )
    from ...generated_kiota.metadata.models.listing_type_policies_response import (
        ListingTypePoliciesResponse,
    )
    from ...generated_kiota.metadata.models.motors_listing_policies_response import (
        MotorsListingPoliciesResponse,
    )
    from ...generated_kiota.metadata.models.multi_compatibility_property_values_request import (
        MultiCompatibilityPropertyValuesRequest,
    )
    from ...generated_kiota.metadata.models.multi_compatibility_property_values_response import (
        MultiCompatibilityPropertyValuesResponse,
    )
    from ...generated_kiota.metadata.models.negotiated_price_policy_response import (
        NegotiatedPricePolicyResponse,
    )
    from ...generated_kiota.metadata.models.product_request import ProductRequest
    from ...generated_kiota.metadata.models.product_response import ProductResponse
    from ...generated_kiota.metadata.models.product_safety_labels_response import (
        ProductSafetyLabelsResponse,
    )
    from ...generated_kiota.metadata.models.property_names_request import (
        PropertyNamesRequest,
    )
    from ...generated_kiota.metadata.models.property_names_response import (
        PropertyNamesResponse,
    )
    from ...generated_kiota.metadata.models.property_values_request import (
        PropertyValuesRequest,
    )
    from ...generated_kiota.metadata.models.property_values_response import (
        PropertyValuesResponse,
    )
    from ...generated_kiota.metadata.models.regulatory_policy_response import (
        RegulatoryPolicyResponse,
    )
    from ...generated_kiota.metadata.models.return_policy_response import (
        ReturnPolicyResponse,
    )
    from ...generated_kiota.metadata.models.sales_tax_jurisdictions import (
        SalesTaxJurisdictions,
    )
    from ...generated_kiota.metadata.models.shipping_carrier_response import (
        ShippingCarrierResponse,
    )
    from ...generated_kiota.metadata.models.shipping_exclude_location_response import (
        ShippingExcludeLocationResponse,
    )
    from ...generated_kiota.metadata.models.shipping_handling_time_response import (
        ShippingHandlingTimeResponse,
    )
    from ...generated_kiota.metadata.models.shipping_location_response import (
        ShippingLocationResponse,
    )
    from ...generated_kiota.metadata.models.shipping_policies_response import (
        ShippingPoliciesResponse,
    )
    from ...generated_kiota.metadata.models.shipping_service_response import (
        ShippingServiceResponse,
    )
    from ...generated_kiota.metadata.models.site_visibility_policies_response import (
        SiteVisibilityPoliciesResponse,
    )
    from ...generated_kiota.metadata.models.specification_request import (
        SpecificationRequest,
    )
    from ...generated_kiota.metadata.models.specification_response import (
        SpecificationResponse,
    )

class MetadataClient(KiotaRestClient):
    def __init__(self, kiota: MetadataApiClient, config: ListingMetadataConfiguration) -> None:
        super().__init__(config)
        self._kiota = kiota

    async def get_automotive_parts_compatibility_policies(
        self,
        marketplace_id: str,
        *,
        filter: Optional[str] = None,
        accept_encoding: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["AutomotivePartsCompatibilityPolicyResponse"]:
        extra_headers: dict[str, str] = {}
        if accept_encoding is not None:
            extra_headers["Accept-Encoding"] = accept_encoding
        query_parameters = Get_automotive_parts_compatibility_policiesRequestBuilder.Get_automotive_parts_compatibility_policiesRequestBuilderGetQueryParameters(filter=filter)
        config = self._request_configuration(request_options, query_parameters=query_parameters, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.marketplace.by_marketplace_id(marketplace_id).get_automotive_parts_compatibility_policies.get(request_configuration=config),
        )

    async def get_category_policies(
        self,
        marketplace_id: str,
        *,
        filter: Optional[str] = None,
        accept_language: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["CategoryPolicyResponse"]:
        extra_headers: dict[str, str] = {}
        if accept_language is not None:
            extra_headers["Accept-Language"] = accept_language
        query_parameters = Get_category_policiesRequestBuilder.Get_category_policiesRequestBuilderGetQueryParameters(filter=filter)
        config = self._request_configuration(request_options, query_parameters=query_parameters, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.marketplace.by_marketplace_id(marketplace_id).get_category_policies.get(request_configuration=config),
        )

    async def get_classified_ad_policies(
        self,
        marketplace_id: str,
        *,
        filter: Optional[str] = None,
        accept_language: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ClassifiedAdPolicyResponse"]:
        extra_headers: dict[str, str] = {}
        if accept_language is not None:
            extra_headers["Accept-Language"] = accept_language
        query_parameters = Get_classified_ad_policiesRequestBuilder.Get_classified_ad_policiesRequestBuilderGetQueryParameters(filter=filter)
        config = self._request_configuration(request_options, query_parameters=query_parameters, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.marketplace.by_marketplace_id(marketplace_id).get_classified_ad_policies.get(request_configuration=config),
        )

    async def get_currencies(
        self,
        marketplace_id: str,
        *,
        accept_language: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["GetCurrenciesResponse"]:
        extra_headers: dict[str, str] = {}
        if accept_language is not None:
            extra_headers["Accept-Language"] = accept_language
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.marketplace.by_marketplace_id(marketplace_id).get_currencies.get(request_configuration=config),
        )

    async def get_extended_producer_responsibility_policies(
        self,
        marketplace_id: str,
        *,
        filter: Optional[str] = None,
        accept_encoding: Optional[str] = None,
        accept_language: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ExtendedProducerResponsibilityPolicyResponse"]:
        extra_headers: dict[str, str] = {}
        if accept_encoding is not None:
            extra_headers["Accept-Encoding"] = accept_encoding
        if accept_language is not None:
            extra_headers["Accept-Language"] = accept_language
        query_parameters = Get_extended_producer_responsibility_policiesRequestBuilder.Get_extended_producer_responsibility_policiesRequestBuilderGetQueryParameters(filter=filter)
        config = self._request_configuration(request_options, query_parameters=query_parameters, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.marketplace.by_marketplace_id(marketplace_id).get_extended_producer_responsibility_policies.get(request_configuration=config),
        )

    async def get_hazardous_materials_labels(
        self,
        marketplace_id: str,
        *,
        accept_language: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["HazardousMaterialDetailsResponse"]:
        extra_headers: dict[str, str] = {}
        if accept_language is not None:
            extra_headers["Accept-Language"] = accept_language
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.marketplace.by_marketplace_id(marketplace_id).get_hazardous_materials_labels.get(request_configuration=config),
        )

    async def get_item_condition_policies(
        self,
        marketplace_id: str,
        *,
        filter: Optional[str] = None,
        accept_encoding: Optional[str] = None,
        accept_language: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ItemConditionPolicyResponse"]:
        extra_headers: dict[str, str] = {}
        if accept_encoding is not None:
            extra_headers["Accept-Encoding"] = accept_encoding
        if accept_language is not None:
            extra_headers["Accept-Language"] = accept_language
        query_parameters = Get_item_condition_policiesRequestBuilder.Get_item_condition_policiesRequestBuilderGetQueryParameters(filter=filter)
        config = self._request_configuration(request_options, query_parameters=query_parameters, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.marketplace.by_marketplace_id(marketplace_id).get_item_condition_policies.get(request_configuration=config),
        )

    async def get_listing_structure_policies(
        self,
        marketplace_id: str,
        *,
        filter: Optional[str] = None,
        accept_encoding: Optional[str] = None,
        accept_language: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ListingStructurePolicyResponse"]:
        extra_headers: dict[str, str] = {}
        if accept_encoding is not None:
            extra_headers["Accept-Encoding"] = accept_encoding
        if accept_language is not None:
            extra_headers["Accept-Language"] = accept_language
        query_parameters = Get_listing_structure_policiesRequestBuilder.Get_listing_structure_policiesRequestBuilderGetQueryParameters(filter=filter)
        config = self._request_configuration(request_options, query_parameters=query_parameters, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.marketplace.by_marketplace_id(marketplace_id).get_listing_structure_policies.get(request_configuration=config),
        )

    async def get_listing_type_policies(
        self,
        marketplace_id: str,
        *,
        filter: Optional[str] = None,
        accept_language: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ListingTypePoliciesResponse"]:
        extra_headers: dict[str, str] = {}
        if accept_language is not None:
            extra_headers["Accept-Language"] = accept_language
        query_parameters = Get_listing_type_policiesRequestBuilder.Get_listing_type_policiesRequestBuilderGetQueryParameters(filter=filter)
        config = self._request_configuration(request_options, query_parameters=query_parameters, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.marketplace.by_marketplace_id(marketplace_id).get_listing_type_policies.get(request_configuration=config),
        )

    async def get_minimum_listing_price_policies(
        self,
        marketplace_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["GetMinimumListingPricePoliciesResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.marketplace.by_marketplace_id(marketplace_id).get_minimum_listing_price_policies.get(request_configuration=config),
        )

    async def get_motors_listing_policies(
        self,
        marketplace_id: str,
        *,
        filter: Optional[str] = None,
        accept_language: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["MotorsListingPoliciesResponse"]:
        extra_headers: dict[str, str] = {}
        if accept_language is not None:
            extra_headers["Accept-Language"] = accept_language
        query_parameters = Get_motors_listing_policiesRequestBuilder.Get_motors_listing_policiesRequestBuilderGetQueryParameters(filter=filter)
        config = self._request_configuration(request_options, query_parameters=query_parameters, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.marketplace.by_marketplace_id(marketplace_id).get_motors_listing_policies.get(request_configuration=config),
        )

    async def get_negotiated_price_policies(
        self,
        marketplace_id: str,
        *,
        filter: Optional[str] = None,
        accept_encoding: Optional[str] = None,
        accept_language: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["NegotiatedPricePolicyResponse"]:
        extra_headers: dict[str, str] = {}
        if accept_encoding is not None:
            extra_headers["Accept-Encoding"] = accept_encoding
        if accept_language is not None:
            extra_headers["Accept-Language"] = accept_language
        query_parameters = Get_negotiated_price_policiesRequestBuilder.Get_negotiated_price_policiesRequestBuilderGetQueryParameters(filter=filter)
        config = self._request_configuration(request_options, query_parameters=query_parameters, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.marketplace.by_marketplace_id(marketplace_id).get_negotiated_price_policies.get(request_configuration=config),
        )

    async def get_product_safety_labels(
        self,
        marketplace_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ProductSafetyLabelsResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.marketplace.by_marketplace_id(marketplace_id).get_product_safety_labels.get(request_configuration=config),
        )

    async def get_regulatory_policies(
        self,
        marketplace_id: str,
        *,
        filter: Optional[str] = None,
        accept_language: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["RegulatoryPolicyResponse"]:
        extra_headers: dict[str, str] = {}
        if accept_language is not None:
            extra_headers["Accept-Language"] = accept_language
        query_parameters = Get_regulatory_policiesRequestBuilder.Get_regulatory_policiesRequestBuilderGetQueryParameters(filter=filter)
        config = self._request_configuration(request_options, query_parameters=query_parameters, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.marketplace.by_marketplace_id(marketplace_id).get_regulatory_policies.get(request_configuration=config),
        )

    async def get_return_policies(
        self,
        marketplace_id: str,
        *,
        filter: Optional[str] = None,
        accept_encoding: Optional[str] = None,
        accept_language: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ReturnPolicyResponse"]:
        extra_headers: dict[str, str] = {}
        if accept_encoding is not None:
            extra_headers["Accept-Encoding"] = accept_encoding
        if accept_language is not None:
            extra_headers["Accept-Language"] = accept_language
        query_parameters = Get_return_policiesRequestBuilder.Get_return_policiesRequestBuilderGetQueryParameters(filter=filter)
        config = self._request_configuration(request_options, query_parameters=query_parameters, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.marketplace.by_marketplace_id(marketplace_id).get_return_policies.get(request_configuration=config),
        )

    async def get_shipping_policies(
        self,
        marketplace_id: str,
        *,
        filter: Optional[str] = None,
        accept_language: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ShippingPoliciesResponse"]:
        extra_headers: dict[str, str] = {}
        if accept_language is not None:
            extra_headers["Accept-Language"] = accept_language
        query_parameters = Get_shipping_policiesRequestBuilder.Get_shipping_policiesRequestBuilderGetQueryParameters(filter=filter)
        config = self._request_configuration(request_options, query_parameters=query_parameters, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.marketplace.by_marketplace_id(marketplace_id).get_shipping_policies.get(request_configuration=config),
        )

    async def get_site_visibility_policies(
        self,
        marketplace_id: str,
        *,
        filter: Optional[str] = None,
        accept_language: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["SiteVisibilityPoliciesResponse"]:
        extra_headers: dict[str, str] = {}
        if accept_language is not None:
            extra_headers["Accept-Language"] = accept_language
        query_parameters = Get_site_visibility_policiesRequestBuilder.Get_site_visibility_policiesRequestBuilderGetQueryParameters(filter=filter)
        config = self._request_configuration(request_options, query_parameters=query_parameters, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.marketplace.by_marketplace_id(marketplace_id).get_site_visibility_policies.get(request_configuration=config),
        )

    async def get_compatibilities_by_specification(
        self,
        body: "SpecificationRequest",
        *,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["SpecificationResponse"]:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.compatibilities.get_compatibilities_by_specification.post(body, request_configuration=config),
        )

    async def get_compatibility_property_names(
        self,
        body: "PropertyNamesRequest",
        *,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["PropertyNamesResponse"]:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.compatibilities.get_compatibility_property_names.post(body, request_configuration=config),
        )

    async def get_compatibility_property_values(
        self,
        body: "PropertyValuesRequest",
        *,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["PropertyValuesResponse"]:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.compatibilities.get_compatibility_property_values.post(body, request_configuration=config),
        )

    async def get_multi_compatibility_property_values(
        self,
        body: "MultiCompatibilityPropertyValuesRequest",
        *,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["MultiCompatibilityPropertyValuesResponse"]:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.compatibilities.get_multi_compatibility_property_values.post(body, request_configuration=config),
        )

    async def get_product_compatibilities(
        self,
        body: "ProductRequest",
        *,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ProductResponse"]:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.compatibilities.get_product_compatibilities.post(body, request_configuration=config),
        )

    async def get_exclude_shipping_locations(
        self,
        marketplace_id: str,
        *,
        accept_language: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ShippingExcludeLocationResponse"]:
        extra_headers: dict[str, str] = {}
        if accept_language is not None:
            extra_headers["Accept-Language"] = accept_language
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.shipping.marketplace.by_marketplace_id(marketplace_id).get_exclude_shipping_locations.get(request_configuration=config),
        )

    async def get_handling_times(
        self,
        marketplace_id: str,
        *,
        accept_language: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ShippingHandlingTimeResponse"]:
        extra_headers: dict[str, str] = {}
        if accept_language is not None:
            extra_headers["Accept-Language"] = accept_language
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.shipping.marketplace.by_marketplace_id(marketplace_id).get_handling_times.get(request_configuration=config),
        )

    async def get_shipping_carriers(
        self,
        marketplace_id: str,
        *,
        accept_language: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ShippingCarrierResponse"]:
        extra_headers: dict[str, str] = {}
        if accept_language is not None:
            extra_headers["Accept-Language"] = accept_language
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.shipping.marketplace.by_marketplace_id(marketplace_id).get_shipping_carriers.get(request_configuration=config),
        )

    async def get_shipping_locations(
        self,
        marketplace_id: str,
        *,
        accept_language: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ShippingLocationResponse"]:
        extra_headers: dict[str, str] = {}
        if accept_language is not None:
            extra_headers["Accept-Language"] = accept_language
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.shipping.marketplace.by_marketplace_id(marketplace_id).get_shipping_locations.get(request_configuration=config),
        )

    async def get_shipping_services(
        self,
        marketplace_id: str,
        *,
        accept_language: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ShippingServiceResponse"]:
        extra_headers: dict[str, str] = {}
        if accept_language is not None:
            extra_headers["Accept-Language"] = accept_language
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.shipping.marketplace.by_marketplace_id(marketplace_id).get_shipping_services.get(request_configuration=config),
        )

    async def get_sales_tax_jurisdictions(
        self,
        country_code: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["SalesTaxJurisdictions"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.country.by_country_code(country_code).sales_tax_jurisdiction.get(request_configuration=config),
        )

