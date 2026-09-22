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
class AspectValueDistribution(AdditionalDataHolder, Parsable):
    """
    This type contains information about one value of a specified aspect. This value serves as a product refinement.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The localized value of the category aspect identified by <strong>refinement.aspectDistributions.localizedAspectName</strong>.
    localized_aspect_value: Optional[str] = None
    # The number of times the value of <strong>localizedAspectValue</strong> has been used for eBay product listings. By comparing this quantity to the <strong>matchCount</strong> for other values of the same aspect, you can present a histogram of the values to sellers, who can use that information to select which aspect value is most appropriate for their product. You can then include the user-selected value in the the <strong>search</strong> call's <strong>aspect_filter</strong> parameter to refine your search.
    match_count: Optional[int] = None
    # A HATEOAS reference that further refines the search with this particular <strong>localizedAspectValue</strong>.
    refinement_href: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AspectValueDistribution:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AspectValueDistribution
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AspectValueDistribution()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "localizedAspectValue": lambda n : setattr(self, 'localized_aspect_value', n.get_str_value()),
            "matchCount": lambda n : setattr(self, 'match_count', n.get_int_value()),
            "refinementHref": lambda n : setattr(self, 'refinement_href', n.get_str_value()),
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
        writer.write_str_value("localizedAspectValue", self.localized_aspect_value)
        writer.write_int_value("matchCount", self.match_count)
        writer.write_str_value("refinementHref", self.refinement_href)
        writer.write_additional_data_value(self.additional_data)
    

