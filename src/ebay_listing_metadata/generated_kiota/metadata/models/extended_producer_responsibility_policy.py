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
    from .extended_producer_responsibility import ExtendedProducerResponsibility

@dataclass
class ExtendedProducerResponsibilityPolicy(AdditionalDataHolder, Parsable):
    """
    A type that defines the Extended Producer Responsibility policy.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The unique identifier for the category under which the policy applies.
    category_id: Optional[str] = None
    # The unique identifier for the category tree under which the policy applies.
    category_tree_id: Optional[str] = None
    # The details regarding the attributes included in the policy, such as their usage guidelines and whether they can be specified at the listing variation level.
    supported_attributes: Optional[list[ExtendedProducerResponsibility]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ExtendedProducerResponsibilityPolicy:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ExtendedProducerResponsibilityPolicy
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ExtendedProducerResponsibilityPolicy()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .extended_producer_responsibility import ExtendedProducerResponsibility

        from .extended_producer_responsibility import ExtendedProducerResponsibility

        fields: dict[str, Callable[[Any], None]] = {
            "categoryId": lambda n : setattr(self, 'category_id', n.get_str_value()),
            "categoryTreeId": lambda n : setattr(self, 'category_tree_id', n.get_str_value()),
            "supportedAttributes": lambda n : setattr(self, 'supported_attributes', n.get_collection_of_object_values(ExtendedProducerResponsibility)),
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
        writer.write_str_value("categoryId", self.category_id)
        writer.write_str_value("categoryTreeId", self.category_tree_id)
        writer.write_collection_of_object_values("supportedAttributes", self.supported_attributes)
        writer.write_additional_data_value(self.additional_data)
    

