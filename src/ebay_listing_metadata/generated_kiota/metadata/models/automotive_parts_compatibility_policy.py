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
    from .compatibility_type_enum import CompatibilityTypeEnum
    from .compatible_vehicle_type_enum import CompatibleVehicleTypeEnum

@dataclass
class AutomotivePartsCompatibilityPolicy(AdditionalDataHolder, Parsable):
    """
    This type contains applicable compatibility policy metadata for the leaf categories returned for the marketplace.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The category ID to which the automotive parts compatibility policies apply.
    category_id: Optional[str] = None
    # A value that indicates the root node of the category tree used for the response set. Each marketplace is based on a category tree whose root node is indicated by this unique category ID value. All category policy information returned by this call pertains to the categories included below this root node of the tree.    <br><br>A <i>category tree</i> is a hierarchical framework of eBay categories that begins at the root node of the tree and extends to include all the child nodes in the tree. Each child node in the tree is an eBay category that is represented by a unique <b>categoryId</b> value. Within a category tree, the root node has no parent node and <i>leaf nodes</i> are nodes that have no child nodes.
    category_tree_id: Optional[str] = None
    # Indicates whether the category supports parts compatibility by either <code>ASSEMBLY</code> or by <code>SPECIFICATION</code>.<br><br><span class="tablenote"><b>Note:</b> Only categories returning the <b>compatibilityBasedOn</b> field support compatibility. Categories where all compatibility fields are missing, or where only <b>compatibilityBasedOn</b> is missing, should be considered as not supporting compatibility.</span>
    compatibility_based_on: Optional[CompatibilityTypeEnum] = None
    # Indicates the compatibility classification of the part based on high-level vehicle types.
    compatible_vehicle_types: Optional[list[CompatibleVehicleTypeEnum]] = None
    # Specifies the maximum number of compatible vehicle-applications allowed per item.
    max_number_of_compatible_vehicles: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AutomotivePartsCompatibilityPolicy:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AutomotivePartsCompatibilityPolicy
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AutomotivePartsCompatibilityPolicy()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .compatibility_type_enum import CompatibilityTypeEnum
        from .compatible_vehicle_type_enum import CompatibleVehicleTypeEnum

        from .compatibility_type_enum import CompatibilityTypeEnum
        from .compatible_vehicle_type_enum import CompatibleVehicleTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "categoryId": lambda n : setattr(self, 'category_id', n.get_str_value()),
            "categoryTreeId": lambda n : setattr(self, 'category_tree_id', n.get_str_value()),
            "compatibilityBasedOn": lambda n : setattr(self, 'compatibility_based_on', n.get_enum_value(CompatibilityTypeEnum)),
            "compatibleVehicleTypes": lambda n : setattr(self, 'compatible_vehicle_types', n.get_collection_of_enum_values(CompatibleVehicleTypeEnum)),
            "maxNumberOfCompatibleVehicles": lambda n : setattr(self, 'max_number_of_compatible_vehicles', n.get_int_value()),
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
        writer.write_enum_value("compatibilityBasedOn", self.compatibility_based_on)
        writer.write_collection_of_enum_values("compatibleVehicleTypes", self.compatible_vehicle_types)
        writer.write_int_value("maxNumberOfCompatibleVehicles", self.max_number_of_compatible_vehicles)
        writer.write_additional_data_value(self.additional_data)
    

