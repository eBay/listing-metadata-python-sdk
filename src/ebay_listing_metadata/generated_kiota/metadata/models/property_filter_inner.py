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

@dataclass
class PropertyFilterInner(AdditionalDataHolder, Parsable):
    """
    This type is used to define the available compatibility property filters.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The name of the property being described.<br><br>For example, typical vehicle property names are 'Make', 'Model', 'Year', 'Engine', and 'Trim', but will vary based on the eBay marketplace and the eBay category. Use the <a href="/develop/api/sell/metadata_api#sell-metadata_api-compatibilities-getcompatibilitypropertynames">getCompatibilityPropertyNames</a> method to retrieve valid property names for a specified category.
    property_name: Optional[str] = None
    # The value for the property specified in the <b>propertyName</b> field.<br><br>For example, if the <b>propertyName</b> is <code>Make</code>, then the <b>propertyValue</b> will be the specific make of the vehicle, such as <code>Toyota</code>. Use the <a href="/develop/api/sell/metadata_api#sell-metadata_api-compatibilities-getcompatibilitypropertyvalues">getCompatibilityPropertyValues</a> to retrieve valid property values associated with a specified property name.
    property_value: Optional[str] = None
    # The unit of measurement of the property being described, if applicable.
    unit_of_measurement: Optional[str] = None
    # The URL associated with the property being described, if applicable.
    url: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PropertyFilterInner:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PropertyFilterInner
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PropertyFilterInner()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "propertyName": lambda n : setattr(self, 'property_name', n.get_str_value()),
            "propertyValue": lambda n : setattr(self, 'property_value', n.get_str_value()),
            "unitOfMeasurement": lambda n : setattr(self, 'unit_of_measurement', n.get_str_value()),
            "url": lambda n : setattr(self, 'url', n.get_str_value()),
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
        writer.write_str_value("propertyName", self.property_name)
        writer.write_str_value("propertyValue", self.property_value)
        writer.write_str_value("unitOfMeasurement", self.unit_of_measurement)
        writer.write_str_value("url", self.url)
        writer.write_additional_data_value(self.additional_data)
    

