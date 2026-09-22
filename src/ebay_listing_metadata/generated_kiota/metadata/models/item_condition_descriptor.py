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
    from .item_condition_descriptor_constraint import ItemConditionDescriptorConstraint
    from .item_condition_descriptor_value import ItemConditionDescriptorValue

@dataclass
class ItemConditionDescriptor(AdditionalDataHolder, Parsable):
    """
    This type is used to display the possible condition descriptors and condition values applicable for a specified category. It also returns usage requirements, maximum length, cardinality, and help text.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container shows the constraints on a condition descriptor, such as the maximum length, default condition descriptor value ID, cardinality, mode, usage, and applicable descriptor IDs.
    condition_descriptor_constraint: Optional[ItemConditionDescriptorConstraint] = None
    # A description of the condition descriptor that directs a user to its condition descriptor values.<br><br> For example, the help text for <code>Card Condition</code> is <code>Select ungraded condition</code>.
    condition_descriptor_help_text: Optional[str] = None
    # The unique identification number of a condition descriptor associated with with a <b>conditionDescriptorName</b>. <br><br>For example, <code>40001</code> is the ID for <code>Card Condition</code>.<br><br>These IDs are used in the addItem family of calls of the <b>Trading API</b> to provide condition descriptor names for the item. These IDs are used by the inventoryItem family of calls of the <b>Inventory API</b> to provide condition descriptor names for the item.
    condition_descriptor_id: Optional[str] = None
    # The human-readable label for the condition descriptor associated with the <b>conditionDescriptorID</b>. <br><br>For example, <code>Card Condition</code> is the condition descriptor name for ID <code>40001</code>
    condition_descriptor_name: Optional[str] = None
    # This array shows the possible values that map to the corresponding <b>conditionDescriptorName</b> values. Constraint information and help text are also shown for each value. <br><br>For example, The ID <code>40001</code> is ID for the condition descriptor <code>card condition</code>. The ID <code>400012</code> is the ID for the <code>Very Good</code> card condition value.
    condition_descriptor_values: Optional[list[ItemConditionDescriptorValue]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ItemConditionDescriptor:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ItemConditionDescriptor
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ItemConditionDescriptor()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .item_condition_descriptor_constraint import ItemConditionDescriptorConstraint
        from .item_condition_descriptor_value import ItemConditionDescriptorValue

        from .item_condition_descriptor_constraint import ItemConditionDescriptorConstraint
        from .item_condition_descriptor_value import ItemConditionDescriptorValue

        fields: dict[str, Callable[[Any], None]] = {
            "conditionDescriptorConstraint": lambda n : setattr(self, 'condition_descriptor_constraint', n.get_object_value(ItemConditionDescriptorConstraint)),
            "conditionDescriptorHelpText": lambda n : setattr(self, 'condition_descriptor_help_text', n.get_str_value()),
            "conditionDescriptorId": lambda n : setattr(self, 'condition_descriptor_id', n.get_str_value()),
            "conditionDescriptorName": lambda n : setattr(self, 'condition_descriptor_name', n.get_str_value()),
            "conditionDescriptorValues": lambda n : setattr(self, 'condition_descriptor_values', n.get_collection_of_object_values(ItemConditionDescriptorValue)),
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
        writer.write_object_value("conditionDescriptorConstraint", self.condition_descriptor_constraint)
        writer.write_str_value("conditionDescriptorHelpText", self.condition_descriptor_help_text)
        writer.write_str_value("conditionDescriptorId", self.condition_descriptor_id)
        writer.write_str_value("conditionDescriptorName", self.condition_descriptor_name)
        writer.write_collection_of_object_values("conditionDescriptorValues", self.condition_descriptor_values)
        writer.write_additional_data_value(self.additional_data)
    

