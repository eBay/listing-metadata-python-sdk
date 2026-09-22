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
class PropertyValuesResponse(AdditionalDataHolder, Parsable):
    """
    This type defines the response fields used in the <b>getCompatibilityPropertyValues</b> method.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The version number of the metadata. This version is upticked whenever there are compatibility name changes for the specified marketplace.
    metadata_version: Optional[str] = None
    # The name of the property specified in the request.
    property_name: Optional[str] = None
    # This array specifies the property values associated with the specified <b>propertyName</b>, in the specified category.
    property_values: Optional[list[str]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PropertyValuesResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PropertyValuesResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PropertyValuesResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "metadataVersion": lambda n : setattr(self, 'metadata_version', n.get_str_value()),
            "propertyName": lambda n : setattr(self, 'property_name', n.get_str_value()),
            "propertyValues": lambda n : setattr(self, 'property_values', n.get_collection_of_primitive_values(str)),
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
        writer.write_str_value("metadataVersion", self.metadata_version)
        writer.write_str_value("propertyName", self.property_name)
        writer.write_collection_of_primitive_values("propertyValues", self.property_values)
        writer.write_additional_data_value(self.additional_data)
    

