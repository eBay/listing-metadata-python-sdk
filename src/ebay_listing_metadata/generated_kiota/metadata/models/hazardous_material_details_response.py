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
    from .hazard_statement import HazardStatement
    from .pictogram import Pictogram
    from .signal_word import SignalWord

@dataclass
class HazardousMaterialDetailsResponse(AdditionalDataHolder, Parsable):
    """
    A type that defines the response fields for the <b>getHazardousMaterialsLabels</b> method.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This array contains available hazardous materials hazard pictograms for the specified marketplace.
    pictograms: Optional[list[Pictogram]] = None
    # This array contains available hazardous materials signal words for the specified marketplace.
    signal_words: Optional[list[SignalWord]] = None
    # This array contains available hazardous materials hazard statements for the specified marketplace.
    statements: Optional[list[HazardStatement]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> HazardousMaterialDetailsResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: HazardousMaterialDetailsResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return HazardousMaterialDetailsResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .hazard_statement import HazardStatement
        from .pictogram import Pictogram
        from .signal_word import SignalWord

        from .hazard_statement import HazardStatement
        from .pictogram import Pictogram
        from .signal_word import SignalWord

        fields: dict[str, Callable[[Any], None]] = {
            "pictograms": lambda n : setattr(self, 'pictograms', n.get_collection_of_object_values(Pictogram)),
            "signalWords": lambda n : setattr(self, 'signal_words', n.get_collection_of_object_values(SignalWord)),
            "statements": lambda n : setattr(self, 'statements', n.get_collection_of_object_values(HazardStatement)),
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
        writer.write_collection_of_object_values("pictograms", self.pictograms)
        writer.write_collection_of_object_values("signalWords", self.signal_words)
        writer.write_collection_of_object_values("statements", self.statements)
        writer.write_additional_data_value(self.additional_data)
    

