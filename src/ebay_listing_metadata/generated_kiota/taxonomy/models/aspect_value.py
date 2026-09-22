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
    from .value_constraint import ValueConstraint

@dataclass
class AspectValue(AdditionalDataHolder, Parsable):
    """
    This type contains a valid value for an aspect, along with any constraints on the occurrence of that value.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The localized value of this aspect.<br><br><span class="tablenote"> <strong>Note:</strong> This value is always localized for the specified marketplace. </span>
    localized_value: Optional[str] = None
    # <i>Not returned if</i> the value of the <b>localizedValue</b> field can always be selected for this aspect of the specified category.<br><br>Contains a list of the dependencies that identify when the value of the <b>localizedValue</b> field is available for the current aspect. Each dependency specifies the values of another aspect of the same category (a <i>control</i> aspect), for which the current value of the current aspect can also be selected by the seller. <br><br>          <b>Example:</b> A shirt is available in three sizes and three colors, but only the Small and Medium sizes come in Green. Thus for the Color aspect, the value Green is constrained by its dependency on Size (the control aspect). Only when the Size aspect value is Small or Medium, can the Color aspect value of Green be selected by the seller.
    value_constraints: Optional[list[ValueConstraint]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AspectValue:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AspectValue
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AspectValue()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .value_constraint import ValueConstraint

        from .value_constraint import ValueConstraint

        fields: dict[str, Callable[[Any], None]] = {
            "localizedValue": lambda n : setattr(self, 'localized_value', n.get_str_value()),
            "valueConstraints": lambda n : setattr(self, 'value_constraints', n.get_collection_of_object_values(ValueConstraint)),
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
        writer.write_str_value("localizedValue", self.localized_value)
        writer.write_collection_of_object_values("valueConstraints", self.value_constraints)
        writer.write_additional_data_value(self.additional_data)
    

