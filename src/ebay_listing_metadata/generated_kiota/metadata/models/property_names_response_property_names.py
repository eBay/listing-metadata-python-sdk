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
    from .property_names_response_property_name_metadata import PropertyNamesResponsePropertyNameMetadata

@dataclass
class PropertyNamesResponsePropertyNames(AdditionalDataHolder, Parsable):
    """
    This type defines the fields associated with a property name.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The display name of a property. This is the localized name of the compatible property.
    property_display_name: Optional[str] = None
    # The canonical name of a property. This value is used as part of the name-value pairs used to specify compatibility.
    property_name: Optional[str] = None
    # This type defines the property name metadata.
    property_name_metadata: Optional[PropertyNamesResponsePropertyNameMetadata] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PropertyNamesResponsePropertyNames:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PropertyNamesResponsePropertyNames
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PropertyNamesResponsePropertyNames()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .property_names_response_property_name_metadata import PropertyNamesResponsePropertyNameMetadata

        from .property_names_response_property_name_metadata import PropertyNamesResponsePropertyNameMetadata

        fields: dict[str, Callable[[Any], None]] = {
            "propertyDisplayName": lambda n : setattr(self, 'property_display_name', n.get_str_value()),
            "propertyName": lambda n : setattr(self, 'property_name', n.get_str_value()),
            "propertyNameMetadata": lambda n : setattr(self, 'property_name_metadata', n.get_object_value(PropertyNamesResponsePropertyNameMetadata)),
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
        writer.write_str_value("propertyDisplayName", self.property_display_name)
        writer.write_str_value("propertyName", self.property_name)
        writer.write_object_value("propertyNameMetadata", self.property_name_metadata)
        writer.write_additional_data_value(self.additional_data)
    

