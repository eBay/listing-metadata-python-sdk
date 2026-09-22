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
    from .aspect_constraint import AspectConstraint
    from .aspect_value import AspectValue
    from .relevance_indicator import RelevanceIndicator

@dataclass
class Aspect(AdditionalDataHolder, Parsable):
    """
    This type contains information about an item attribute (for example, color) that is appropriate or necessary for accurately describing items in a particular leaf category. Sellers are required or encouraged to provide one or more values of this aspect when offering an item in that category on eBay.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Information about the formatting, occurrence, and support of this aspect.
    aspect_constraint: Optional[AspectConstraint] = None
    # A list of valid values for this aspect (for example: <code>Red</code>, <code>Green</code>, and <code>Blue</code>), along with any constraints on those values.
    aspect_values: Optional[list[AspectValue]] = None
    # The localized name of this aspect (for example: <code>Colour</code> on the eBay UK site). <br><br><span class="tablenote"> <strong>Note:</strong> This name is always localized for the specified marketplace. </span>
    localized_aspect_name: Optional[str] = None
    # The relevance of this aspect. This field is returned if eBay has data on how many searches have been performed for listings in the category using this item aspect.<br><br><span class="tablenote"> <strong>Note:</strong> This container is restricted to applications that have been granted permission to access this feature. You must submit an <a href="https://developer.ebay.com/my/support/tickets?tab=app-check " target="_blank">App Check ticket</a> to request this access. In the App Check form, add a note to the <b>Application Title/Summary</b> and/or <b>Application Details</b> fields that you want access to 'Buyer Demand Data' in the Taxonomy API.</span>
    relevance_indicator: Optional[RelevanceIndicator] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Aspect:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Aspect
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Aspect()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .aspect_constraint import AspectConstraint
        from .aspect_value import AspectValue
        from .relevance_indicator import RelevanceIndicator

        from .aspect_constraint import AspectConstraint
        from .aspect_value import AspectValue
        from .relevance_indicator import RelevanceIndicator

        fields: dict[str, Callable[[Any], None]] = {
            "aspectConstraint": lambda n : setattr(self, 'aspect_constraint', n.get_object_value(AspectConstraint)),
            "aspectValues": lambda n : setattr(self, 'aspect_values', n.get_collection_of_object_values(AspectValue)),
            "localizedAspectName": lambda n : setattr(self, 'localized_aspect_name', n.get_str_value()),
            "relevanceIndicator": lambda n : setattr(self, 'relevance_indicator', n.get_object_value(RelevanceIndicator)),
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
        writer.write_object_value("aspectConstraint", self.aspect_constraint)
        writer.write_collection_of_object_values("aspectValues", self.aspect_values)
        writer.write_str_value("localizedAspectName", self.localized_aspect_name)
        writer.write_object_value("relevanceIndicator", self.relevance_indicator)
        writer.write_additional_data_value(self.additional_data)
    

