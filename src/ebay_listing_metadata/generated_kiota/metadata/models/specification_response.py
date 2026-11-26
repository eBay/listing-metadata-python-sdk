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
    from .compatibility import Compatibility
    from .pagination import Pagination

@dataclass
class SpecificationResponse(AdditionalDataHolder, Parsable):
    """
    This type defines the fields used in the <b>getCompatibilitiesBySpecification</b> response.<br><br><b>pagination:</b> <div class="msgbox_important"><p class="msgbox_importantInDiv" data-mc-autonum="&lt;b&gt;&lt;span style=&quot;color: #dd1e31;&quot; class=&quot;mcFormatColor&quot;&gt;Important! &lt;/span&gt;&lt;/b&gt;"><span class="autonumber"><span><b><span style="color: #dd1e31;" class="mcFormatColor">Important!</span></b></span></span> Not currently returned. For future use. </p></div> <!-- This container returns the pagination settings for the result set.-->
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container returns the list of all compatible application name-value pairs for the given filter criteria.
    compatibilities: Optional[list[Compatibility]] = None
    # This type defines the pagination settings for a result set.
    pagination: Optional[Pagination] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SpecificationResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SpecificationResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SpecificationResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .compatibility import Compatibility
        from .pagination import Pagination

        from .compatibility import Compatibility
        from .pagination import Pagination

        fields: dict[str, Callable[[Any], None]] = {
            "compatibilities": lambda n : setattr(self, 'compatibilities', n.get_collection_of_object_values(Compatibility)),
            "pagination": lambda n : setattr(self, 'pagination', n.get_object_value(Pagination)),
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
        writer.write_collection_of_object_values("compatibilities", self.compatibilities)
        writer.write_object_value("pagination", self.pagination)
        writer.write_additional_data_value(self.additional_data)
    

