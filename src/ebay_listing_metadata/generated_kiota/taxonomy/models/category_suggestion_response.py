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
    from .category_suggestion import CategorySuggestion

@dataclass
class CategorySuggestionResponse(AdditionalDataHolder, Parsable):
    """
    This type contains an array of suggested category tree nodes that are considered by eBay to most closely correspond to the keywords provided in a query string, from a specified category tree.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Contains details about one or more suggested categories that correspond to the provided keywords. The array of suggested categories is sorted in order of eBay's confidence of the relevance of each category (the first category is the most relevant).<br><br><span class="tablenote"> <strong><span style="color:red">Important:</span></strong> This call is not supported in the Sandbox environment. It will return a response payload in which the <b>categoryName</b> fields contain random or boilerplate text regardless of the query submitted. </span>
    category_suggestions: Optional[list[CategorySuggestion]] = None
    # The unique identifier of the eBay category tree from which suggestions are returned.
    category_tree_id: Optional[str] = None
    # The version of the category tree identified by <b>categoryTreeId</b>. It's a good idea to cache this value for comparison so you can determine if this category tree has been modified in subsequent calls.
    category_tree_version: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CategorySuggestionResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CategorySuggestionResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CategorySuggestionResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .category_suggestion import CategorySuggestion

        from .category_suggestion import CategorySuggestion

        fields: dict[str, Callable[[Any], None]] = {
            "categorySuggestions": lambda n : setattr(self, 'category_suggestions', n.get_collection_of_object_values(CategorySuggestion)),
            "categoryTreeId": lambda n : setattr(self, 'category_tree_id', n.get_str_value()),
            "categoryTreeVersion": lambda n : setattr(self, 'category_tree_version', n.get_str_value()),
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
        writer.write_collection_of_object_values("categorySuggestions", self.category_suggestions)
        writer.write_str_value("categoryTreeId", self.category_tree_id)
        writer.write_str_value("categoryTreeVersion", self.category_tree_version)
        writer.write_additional_data_value(self.additional_data)
    

