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
    from .property_names_response_property_names import PropertyNamesResponsePropertyNames

@dataclass
class PropertyNamesResponseProperties(AdditionalDataHolder, Parsable):
    """
    This type defines the properties and dataset for a specified category.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This field defines the types of properties that are returned for the specified catalog-enabled category.<br><br><b>Valid values:</b><ul><li><code>DisplayableProductDetails</code>: Properties for use in a user interface to describe products.</li><li><code>DisplayableSearchResults</code>: Properties for use in results for product searches.</li><li><code>Searchable</code>: Properties for use in searches.</li><li><code>Sortable</code>: Properties that are suitable for sorting.</li></ul>
    dataset: Optional[str] = None
    # This array specifies the names of the properties associated with the specified category in the specified marketplace.<br><br>For example, typical vehicle property names are 'Make', 'Model', 'Year', 'Engine', and 'Trim', but will vary based on the eBay marketplace and the eBay category.
    property_names: Optional[list[PropertyNamesResponsePropertyNames]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PropertyNamesResponseProperties:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PropertyNamesResponseProperties
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PropertyNamesResponseProperties()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .property_names_response_property_names import PropertyNamesResponsePropertyNames

        from .property_names_response_property_names import PropertyNamesResponsePropertyNames

        fields: dict[str, Callable[[Any], None]] = {
            "dataset": lambda n : setattr(self, 'dataset', n.get_str_value()),
            "propertyNames": lambda n : setattr(self, 'property_names', n.get_collection_of_object_values(PropertyNamesResponsePropertyNames)),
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
        writer.write_str_value("dataset", self.dataset)
        writer.write_collection_of_object_values("propertyNames", self.property_names)
        writer.write_additional_data_value(self.additional_data)
    

