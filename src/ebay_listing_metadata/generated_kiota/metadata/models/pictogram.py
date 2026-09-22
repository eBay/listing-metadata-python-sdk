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
class Pictogram(AdditionalDataHolder, Parsable):
    """
    A type that describes pictograms for hazardous materials labels.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The description of the pictogram localized to the default language of the marketplace. For sample values, see <a href='/api-docs/sell/static/metadata/feature-regulatorhazmatcontainer.html#Pictogra' target='_blank'>Pictogram sample values</a>.
    pictogram_description: Optional[str] = None
    # The identifier of the pictogram. For sample values, see <a href='/api-docs/sell/static/metadata/feature-regulatorhazmatcontainer.html#Pictogra' target='_blank'>Pictogram sample values</a>.
    pictogram_id: Optional[str] = None
    # The URL of the pictogram.
    pictogram_url: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Pictogram:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Pictogram
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Pictogram()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "pictogramDescription": lambda n : setattr(self, 'pictogram_description', n.get_str_value()),
            "pictogramId": lambda n : setattr(self, 'pictogram_id', n.get_str_value()),
            "pictogramUrl": lambda n : setattr(self, 'pictogram_url', n.get_str_value()),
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
        writer.write_str_value("pictogramDescription", self.pictogram_description)
        writer.write_str_value("pictogramId", self.pictogram_id)
        writer.write_str_value("pictogramUrl", self.pictogram_url)
        writer.write_additional_data_value(self.additional_data)
    

