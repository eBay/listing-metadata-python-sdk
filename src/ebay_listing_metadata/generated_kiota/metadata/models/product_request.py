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
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .disabled_product_filter import DisabledProductFilter
    from .pagination_input import PaginationInput
    from .product_identifier import ProductIdentifier
    from .property_filter_inner import PropertyFilterInner
    from .sort_order_inner import SortOrderInner

@dataclass
class ProductRequest(AdditionalDataHolder, Parsable):
    """
    This type defines the request fields for the <b>getProductCompatibilities</b> method.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This array is used to filter the properties of an application, such as a vehicle's make or model, that will be returned in the response.<br><br>Application property filters are specified as name-value pairs. Only products compatible with these name-value pairs will be returned.
    application_property_filters: Optional[list[PropertyFilterInner]] = None
    # This array defines the type of properties that are returned for the catalog-enabled category.<br><br>For example, if you specify <code>Searchable</code>, the compatibility details will contain properties that can be used to search for products, such as make or model.<br><br><span class="tablenote"><b>Note:</b> This field cannot be used alongside <b>dataPropertyName</b>. If both are used, an error will occur.</span><br><b>Valid values:</b><ul><li><code>DisplayableProductDetails</code>: Properties for use in a user interface to describe products.</li><li><code>DisplayableSearchResults</code>: Properties for use in results for product searches.</li><li><code>Searchable</code>: Properties for use in searches.</li><li><code>Sortable</code>: Properties that are suitable for sorting.</li></ul><br><b>Default:</b> <code>DisplayableSearchResults</code>
    dataset: Optional[list[str]] = None
    # This comma-delimted array can be used to define the specific property name(s) that will be returned in the response.<br><br>For example, if you specify <code>Engine</code>, the result set will only contain engines that are compatible with the input criteria.<br><br><span class="tablenote"><b>Note:</b> This array cannot be used alongside <b>dataset</b>. If both are used, an error will occur.</span>
    dataset_property_name: Optional[list[str]] = None
    # This container can be used to specify whether or not to filter out products which are disabled for selling on eBay and/or disabled for product review. 
    disabled_product_filter: Optional[DisabledProductFilter] = None
    # This container controls the pagination of the result set.
    pagination_input: Optional[PaginationInput] = None
    # This container is used to provide unique identifier for the product. The product identifier consists of an identifier type and value, and are unique across all sites.
    product_identifier: Optional[ProductIdentifier] = None
    # This array controls the sort order of compatibility properties.
    sort_orders: Optional[list[SortOrderInner]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ProductRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ProductRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ProductRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .disabled_product_filter import DisabledProductFilter
        from .pagination_input import PaginationInput
        from .product_identifier import ProductIdentifier
        from .property_filter_inner import PropertyFilterInner
        from .sort_order_inner import SortOrderInner

        from .disabled_product_filter import DisabledProductFilter
        from .pagination_input import PaginationInput
        from .product_identifier import ProductIdentifier
        from .property_filter_inner import PropertyFilterInner
        from .sort_order_inner import SortOrderInner

        fields: dict[str, Callable[[Any], None]] = {
            "applicationPropertyFilters": lambda n : setattr(self, 'application_property_filters', n.get_collection_of_object_values(PropertyFilterInner)),
            "dataset": lambda n : setattr(self, 'dataset', n.get_collection_of_primitive_values(str)),
            "datasetPropertyName": lambda n : setattr(self, 'dataset_property_name', n.get_collection_of_primitive_values(str)),
            "disabledProductFilter": lambda n : setattr(self, 'disabled_product_filter', n.get_object_value(DisabledProductFilter)),
            "paginationInput": lambda n : setattr(self, 'pagination_input', n.get_object_value(PaginationInput)),
            "productIdentifier": lambda n : setattr(self, 'product_identifier', n.get_object_value(ProductIdentifier)),
            "sortOrders": lambda n : setattr(self, 'sort_orders', n.get_collection_of_object_values(SortOrderInner)),
        }
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_collection_of_object_values("applicationPropertyFilters", self.application_property_filters)
        writer.write_collection_of_primitive_values("dataset", self.dataset)
        writer.write_collection_of_primitive_values("datasetPropertyName", self.dataset_property_name)
        writer.write_object_value("disabledProductFilter", self.disabled_product_filter)
        writer.write_object_value("paginationInput", self.pagination_input)
        writer.write_object_value("productIdentifier", self.product_identifier)
        writer.write_collection_of_object_values("sortOrders", self.sort_orders)
        writer.write_additional_data_value(self.additional_data)
    

