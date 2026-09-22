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
    from .item_condition_descriptor import ItemConditionDescriptor
    from .usage_enum import UsageEnum

@dataclass
class ItemCondition(AdditionalDataHolder, Parsable):
    """
    <span class="tablenote"><b>Note: </b>In all eBay marketplaces, Condition ID 2000 now maps to an item condition of 'Certified Refurbished', and not 'Manufacturer Refurbished'. To list an item as 'Certified Refurbished', a seller must be pre-qualified by eBay for this feature. Any seller who is not eligible for this feature will be blocked if they try to create a new listing or revise an existing listing with this item condition. Any active listings on any eBay marketplace that had 'Manufacturer Refurbished' as the item condition should have been automatically updated by eBay to the 'Seller Refurbished' item condition (Condition ID 2500). <br><br> Any seller that is interested in eligibility requirements to list with 'Certified Refurbished' should see the <a href="https://pages.ebay.com/seller-center/listing-and-marketing/certified-refurbished-program.html " target="_blank">Certified refurbished program</a> page in Seller Center. </span>
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The human-readable label for the condition (e.g., "New"). This value is typically localized for each site.  <br><br>Note that the display name can vary by category. For example, the description for condition ID <code>1000</code> could be called "New: with Tags" in one category and "Brand New" in another. For details on condition IDs and descriptions, see <a href='/api-docs/sell/static/metadata/condition-id-values.html' target='_blank'>Item condition ID and name values</a>.
    condition_description: Optional[str] = None
    # This array contains the possible condition descriptors and condition descriptor values applicable for the specified category. It also returns usage requirements, maximum length, cardinality, and help text.<br><br><span class="tablenote"><b>Note:</b> This array is only returned for categories that support condition descriptors.</span>
    condition_descriptors: Optional[list[ItemConditionDescriptor]] = None
    # A detailed description of the condition denoted by the <b>conditionID</b> and <b>conditionDescription</b>. 
    condition_help_text: Optional[str] = None
    # The ID value of the selected item condition. For information on the supported condition ID values, see <a href='/api-docs/sell/static/metadata/condition-id-values.html' target='_blank'>Item condition ID and name values</a>.
    condition_id: Optional[str] = None
    # The value returned in this field indicates if there are any usage restrictions or requirements for the corresponding item condition in the corresponding category.<br><br><span class="tablenote"><b>Note:</b> Currently, the only supported value is 'RESTRICTED', and this field will only be returned for the following conditions: 2000, 2010, 2020, 2030. Sellers must be pre-approved to use any of these item conditions.</span>
    usage: Optional[UsageEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ItemCondition:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ItemCondition
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ItemCondition()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .item_condition_descriptor import ItemConditionDescriptor
        from .usage_enum import UsageEnum

        from .item_condition_descriptor import ItemConditionDescriptor
        from .usage_enum import UsageEnum

        fields: dict[str, Callable[[Any], None]] = {
            "conditionDescription": lambda n : setattr(self, 'condition_description', n.get_str_value()),
            "conditionDescriptors": lambda n : setattr(self, 'condition_descriptors', n.get_collection_of_object_values(ItemConditionDescriptor)),
            "conditionHelpText": lambda n : setattr(self, 'condition_help_text', n.get_str_value()),
            "conditionId": lambda n : setattr(self, 'condition_id', n.get_str_value()),
            "usage": lambda n : setattr(self, 'usage', n.get_enum_value(UsageEnum)),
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
        writer.write_str_value("conditionDescription", self.condition_description)
        writer.write_collection_of_object_values("conditionDescriptors", self.condition_descriptors)
        writer.write_str_value("conditionHelpText", self.condition_help_text)
        writer.write_str_value("conditionId", self.condition_id)
        writer.write_enum_value("usage", self.usage)
        writer.write_additional_data_value(self.additional_data)
    

