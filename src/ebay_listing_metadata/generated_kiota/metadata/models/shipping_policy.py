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
    from .amount import Amount

@dataclass
class ShippingPolicy(AdditionalDataHolder, Parsable):
    """
    This type contains applicable shipping policy metadata for the leaf categories returned for the marketplace.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The unique identifier of the eBay leaf category for which metadata is being returned.
    category_id: Optional[str] = None
    # The unique identifier of the category tree.
    category_tree_id: Optional[str] = None
    # Indicates if the Global Shipping Program (GSP) is supported for the category.
    global_shipping_enabled: Optional[bool] = None
    # Returns the applicable max cap per shipping cost for shipping service group1.
    group1_max_flat_shipping_cost: Optional[Amount] = None
    # Returns the applicable max cap per shipping cost for shipping service group2.
    group2_max_flat_shipping_cost: Optional[Amount] = None
    # Returns the applicable max cap per shipping cost for shipping service group3.
    group3_max_flat_shipping_cost: Optional[Amount] = None
    # Indicates if a seller's stated handling time is enabled for a category. A handling time is generally needed for items that are shipped to the buyer, but not necessarily applicable to freight shipping or local pickup.
    handling_time_enabled: Optional[bool] = None
    # The maximum cost the seller can charge for the first domestic flat-rate shipping service. Mutually exclusive with the GroupNMaxFlatShippingCost elements.
    max_flat_shipping_cost: Optional[Amount] = None
    # Indicates whether the category requires sellers to specify shipping details at listing time.
    shipping_terms_required: Optional[bool] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ShippingPolicy:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ShippingPolicy
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ShippingPolicy()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount

        from .amount import Amount

        fields: dict[str, Callable[[Any], None]] = {
            "categoryId": lambda n : setattr(self, 'category_id', n.get_str_value()),
            "categoryTreeId": lambda n : setattr(self, 'category_tree_id', n.get_str_value()),
            "globalShippingEnabled": lambda n : setattr(self, 'global_shipping_enabled', n.get_bool_value()),
            "group1MaxFlatShippingCost": lambda n : setattr(self, 'group1_max_flat_shipping_cost', n.get_object_value(Amount)),
            "group2MaxFlatShippingCost": lambda n : setattr(self, 'group2_max_flat_shipping_cost', n.get_object_value(Amount)),
            "group3MaxFlatShippingCost": lambda n : setattr(self, 'group3_max_flat_shipping_cost', n.get_object_value(Amount)),
            "handlingTimeEnabled": lambda n : setattr(self, 'handling_time_enabled', n.get_bool_value()),
            "maxFlatShippingCost": lambda n : setattr(self, 'max_flat_shipping_cost', n.get_object_value(Amount)),
            "shippingTermsRequired": lambda n : setattr(self, 'shipping_terms_required', n.get_bool_value()),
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
        writer.write_str_value("categoryTreeId", self.category_tree_id)
        writer.write_bool_value("globalShippingEnabled", self.global_shipping_enabled)
        writer.write_object_value("group1MaxFlatShippingCost", self.group1_max_flat_shipping_cost)
        writer.write_object_value("group2MaxFlatShippingCost", self.group2_max_flat_shipping_cost)
        writer.write_object_value("group3MaxFlatShippingCost", self.group3_max_flat_shipping_cost)
        writer.write_bool_value("handlingTimeEnabled", self.handling_time_enabled)
        writer.write_object_value("maxFlatShippingCost", self.max_flat_shipping_cost)
        writer.write_bool_value("shippingTermsRequired", self.shipping_terms_required)
        writer.write_additional_data_value(self.additional_data)
    

