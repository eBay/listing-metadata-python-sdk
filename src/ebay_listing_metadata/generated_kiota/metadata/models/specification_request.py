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
    from .pagination_input import PaginationInput
    from .property_filter_inner import PropertyFilterInner
    from .sort_order_inner import SortOrderInner

@dataclass
class SpecificationRequest(AdditionalDataHolder, Parsable):
    """
    This type provides the properties and specifications to use to search for compatibilities.<br><br><b>paginationInput:</b> <div class="msgbox_important"><p class="msgbox_importantInDiv" data-mc- autonum="&lt;b&gt;&lt;span style=&quot;color: #dd1e31;&quot; class=&quot;mcFormatColor&quot;&gt;Important! &lt;/span&gt;&lt;/b&gt;"><span class="autonumber"><span><b><span style="color: #dd1e31;" class="mcFormatColor">Important!</span></b></span></span> Pagination is not yet supported by this method. If this container is included in the request, it will be ignored.</p></div>
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The unique identifier of the eBay leaf category for which compatibility details are being retrieved. This category must be a valid eBay category on the specified eBay marketplace, and the category must support parts compatibility for cars, trucks, or motorcycles.<br><br>Use the <a href="/develop/api/sell/metadata_api#sell-metadata_api-marketplace-getautomotivepartscompatibilitypolicies">getAutomotivePartsCompatibilityPolicies</a> method to retrieve a list of categories that support parts compatibility by specification. For the categories in the response that support compatibility by specification, you’ll see <code>SPECIFICATIONS</code> as the value for the <b>compatibilityBasedOn</b> field 
    category_id: Optional[str] = None
    # This comma-delimited array can be used to restrict the number of compatible application name-value pairs returned in the response by specifying the properties that the seller wishes to be included in the response.<br><br>Only compatible applications with the specified properties will be returned. Properties that can be specified here include make, model, year, and trim.
    compatibility_property_filters: Optional[list[PropertyFilterInner]] = None
    # This field can be used to define the type of properties that will be returned in the response.<br><br> For example, if you specify <code>Searchable</code>, the compatibility details will contain properties that can be used to search for products, such as make or model.<br><br><span class="tablenote"><b>Note:</b> This field cannot be used alongside <b>datasetPropertyName</b>. If both are used, an error will occur.</span><br><b>Valid values:</b><ul><li><code>DisplayableProductDetails</code>: Properties for use in a user interface to describe products.</li><li><code>DisplayableSearchResults</code>: Properties for use in results for product searches.</li><li><code>Searchable</code>: Properties for use in searches.</li><li><code>Sortable</code>: Properties that are suitable for sorting.</li></ul><b>Default value:</b> <code>DisplayableSearchResults</code>
    dataset: Optional[str] = None
    # This comma-delimited array can be used to define the specific property name(s) that will be returned in the response.<br><br>For example, if you specify <code>Engine</code>, the result set will only contain engines that are compatible with the input criteria.<br><br><span class="tablenote"><b>Note:</b> This array cannot be used alongside <b>dataset</b>. If both are used, an error will occur.</span>
    dataset_property_name: Optional[list[str]] = None
    # This boolean can be used to specify that the compatibilities returned in the response are to be defined by an exact match on the input value of specification properties.<br><br>By default, an expanded compatibility match is done when it applies, such as for Load Index, where a compatible vehicle is one that has a load index requirement that is less than or equal to the input. By specifying this field as <code>true</code>, only exact matches are returned.
    exact_match: Optional[bool] = None
    # This type defines the fields used to control the pagination of the result set.
    pagination_input: Optional[PaginationInput] = None
    # This array specifies the sorting order of the compatibility properties. Any of the searchable properties can be used to specify search order. Up to 5 levels of sort order may be specified.<br><br><span class="tablenote"><b>Note:</b> If no sort order is specified through this field, the default sort order of <b>popularity descending</b> is applied.</span>
    sort_orders: Optional[list[SortOrderInner]] = None
    # This array defines the specifications of the part, in the form of name-value pairs, for which compatible applications will be retrieved.
    specifications: Optional[list[PropertyFilterInner]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SpecificationRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SpecificationRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SpecificationRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .pagination_input import PaginationInput
        from .property_filter_inner import PropertyFilterInner
        from .sort_order_inner import SortOrderInner

        from .pagination_input import PaginationInput
        from .property_filter_inner import PropertyFilterInner
        from .sort_order_inner import SortOrderInner

        fields: dict[str, Callable[[Any], None]] = {
            "categoryId": lambda n : setattr(self, 'category_id', n.get_str_value()),
            "compatibilityPropertyFilters": lambda n : setattr(self, 'compatibility_property_filters', n.get_collection_of_object_values(PropertyFilterInner)),
            "dataset": lambda n : setattr(self, 'dataset', n.get_str_value()),
            "datasetPropertyName": lambda n : setattr(self, 'dataset_property_name', n.get_collection_of_primitive_values(str)),
            "exactMatch": lambda n : setattr(self, 'exact_match', n.get_bool_value()),
            "paginationInput": lambda n : setattr(self, 'pagination_input', n.get_object_value(PaginationInput)),
            "sortOrders": lambda n : setattr(self, 'sort_orders', n.get_collection_of_object_values(SortOrderInner)),
            "specifications": lambda n : setattr(self, 'specifications', n.get_collection_of_object_values(PropertyFilterInner)),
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
        writer.write_str_value("categoryId", self.category_id)
        writer.write_collection_of_object_values("compatibilityPropertyFilters", self.compatibility_property_filters)
        writer.write_str_value("dataset", self.dataset)
        writer.write_collection_of_primitive_values("datasetPropertyName", self.dataset_property_name)
        writer.write_bool_value("exactMatch", self.exact_match)
        writer.write_object_value("paginationInput", self.pagination_input)
        writer.write_collection_of_object_values("sortOrders", self.sort_orders)
        writer.write_collection_of_object_values("specifications", self.specifications)
        writer.write_additional_data_value(self.additional_data)
    

