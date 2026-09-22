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
    from .cardinality_enum import CardinalityEnum
    from .descriptor_usage_enum import DescriptorUsageEnum
    from .mode_enum import ModeEnum

@dataclass
class ItemConditionDescriptorConstraint(AdditionalDataHolder, Parsable):
    """
    This type specifies the constraints on a condition descriptor, such as the maximum length, default condition descriptor value ID, cardinality, mode, usage, and applicable descriptor IDs.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This array is returned if the corresponding condition descriptor requires that one or more other associated condition descriptors must also be specified in a listing. The condition descriptor IDs for the associated condition descriptors are returned here.<br><br>For example, the <code>Grade</code> and <code>Grader</code> condition descriptors must always be specified together in a listing for Graded cards.
    applicable_to_condition_descriptor_ids: Optional[list[str]] = None
    # The value returned in this field indicates whether a condition descriptor can have a single value or multiple values.
    cardinality: Optional[CardinalityEnum] = None
    # The default condition descriptor value that will be set if there are multiple values.
    default_condition_descriptor_value_id: Optional[str] = None
    # The maximum characters allowed for a condition descriptor. This field is only returned/applicable for condition descriptors that allow free text for condition descriptor values. 
    max_length: Optional[int] = None
    # The value returned in this field indicates whether the supported values for a condition descriptor are predefined or if the seller manually specified the value.<br><br><span class="tablenote"><b>Note:</b> <code>FREE_TEXT</code> is currently only applicable to the Certification Number condition descriptor.</span>
    mode: Optional[ModeEnum] = None
    # This value indicates whether or not the condition descriptor is required for the item condition. Currently, this field is only returned if the condition descriptor is required for the item condition.
    usage: Optional[DescriptorUsageEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ItemConditionDescriptorConstraint:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ItemConditionDescriptorConstraint
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ItemConditionDescriptorConstraint()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .cardinality_enum import CardinalityEnum
        from .descriptor_usage_enum import DescriptorUsageEnum
        from .mode_enum import ModeEnum

        from .cardinality_enum import CardinalityEnum
        from .descriptor_usage_enum import DescriptorUsageEnum
        from .mode_enum import ModeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "applicableToConditionDescriptorIds": lambda n : setattr(self, 'applicable_to_condition_descriptor_ids', n.get_collection_of_primitive_values(str)),
            "cardinality": lambda n : setattr(self, 'cardinality', n.get_enum_value(CardinalityEnum)),
            "defaultConditionDescriptorValueId": lambda n : setattr(self, 'default_condition_descriptor_value_id', n.get_str_value()),
            "maxLength": lambda n : setattr(self, 'max_length', n.get_int_value()),
            "mode": lambda n : setattr(self, 'mode', n.get_enum_value(ModeEnum)),
            "usage": lambda n : setattr(self, 'usage', n.get_enum_value(DescriptorUsageEnum)),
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
        writer.write_collection_of_primitive_values("applicableToConditionDescriptorIds", self.applicable_to_condition_descriptor_ids)
        writer.write_enum_value("cardinality", self.cardinality)
        writer.write_str_value("defaultConditionDescriptorValueId", self.default_condition_descriptor_value_id)
        writer.write_int_value("maxLength", self.max_length)
        writer.write_enum_value("mode", self.mode)
        writer.write_enum_value("usage", self.usage)
        writer.write_additional_data_value(self.additional_data)
    

