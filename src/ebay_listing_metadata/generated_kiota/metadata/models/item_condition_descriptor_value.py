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
    from .item_condition_descriptor_value_constraint import ItemConditionDescriptorValueConstraint

@dataclass
class ItemConditionDescriptorValue(AdditionalDataHolder, Parsable):
    """
    This type displays the possible values for the corresponding condition descriptor, along with help text and constraint information.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Additional information about the the condition of the item that is not included in the <b>conditionDescriptorValueHelpText</b> field.
    condition_descriptor_value_additional_help_text: Optional[list[str]] = None
    # The constraints on a condition descriptor value, such as which descriptor value IDs and Descriptor ID it is associated with.
    condition_descriptor_value_constraints: Optional[list[ItemConditionDescriptorValueConstraint]] = None
    # A detailed description of the condition descriptor value. 
    condition_descriptor_value_help_text: Optional[str] = None
    # The unique identification number of a condition descriptor value associated with the <b>conditionDescriptorValueName</b>.
    condition_descriptor_value_id: Optional[str] = None
    # The human-readable label for the condition descriptor value associated with the <b>conditionDescriptorValueID</b>.
    condition_descriptor_value_name: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ItemConditionDescriptorValue:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ItemConditionDescriptorValue
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ItemConditionDescriptorValue()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .item_condition_descriptor_value_constraint import ItemConditionDescriptorValueConstraint

        from .item_condition_descriptor_value_constraint import ItemConditionDescriptorValueConstraint

        fields: dict[str, Callable[[Any], None]] = {
            "conditionDescriptorValueAdditionalHelpText": lambda n : setattr(self, 'condition_descriptor_value_additional_help_text', n.get_collection_of_primitive_values(str)),
            "conditionDescriptorValueConstraints": lambda n : setattr(self, 'condition_descriptor_value_constraints', n.get_collection_of_object_values(ItemConditionDescriptorValueConstraint)),
            "conditionDescriptorValueHelpText": lambda n : setattr(self, 'condition_descriptor_value_help_text', n.get_str_value()),
            "conditionDescriptorValueId": lambda n : setattr(self, 'condition_descriptor_value_id', n.get_str_value()),
            "conditionDescriptorValueName": lambda n : setattr(self, 'condition_descriptor_value_name', n.get_str_value()),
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
        writer.write_collection_of_primitive_values("conditionDescriptorValueAdditionalHelpText", self.condition_descriptor_value_additional_help_text)
        writer.write_collection_of_object_values("conditionDescriptorValueConstraints", self.condition_descriptor_value_constraints)
        writer.write_str_value("conditionDescriptorValueHelpText", self.condition_descriptor_value_help_text)
        writer.write_str_value("conditionDescriptorValueId", self.condition_descriptor_value_id)
        writer.write_str_value("conditionDescriptorValueName", self.condition_descriptor_value_name)
        writer.write_additional_data_value(self.additional_data)
    

