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
    from .generic_usage_enum import GenericUsageEnum
    from .regulatory_attribute_enum import RegulatoryAttributeEnum

@dataclass
class RegulatoryAttribute(AdditionalDataHolder, Parsable):
    """
    A type that defines the attributes of a regulatory policy.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # A unique value identifying a specific regulatory attribute.
    name: Optional[RegulatoryAttributeEnum] = None
    # The enumeration value in this field indicates whether the corresponding attribute is recommended or required for the corresponding leaf category.
    usage: Optional[GenericUsageEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> RegulatoryAttribute:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: RegulatoryAttribute
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return RegulatoryAttribute()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .generic_usage_enum import GenericUsageEnum
        from .regulatory_attribute_enum import RegulatoryAttributeEnum

        from .generic_usage_enum import GenericUsageEnum
        from .regulatory_attribute_enum import RegulatoryAttributeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "name": lambda n : setattr(self, 'name', n.get_enum_value(RegulatoryAttributeEnum)),
            "usage": lambda n : setattr(self, 'usage', n.get_enum_value(GenericUsageEnum)),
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
        writer.write_enum_value("name", self.name)
        writer.write_enum_value("usage", self.usage)
        writer.write_additional_data_value(self.additional_data)
    

