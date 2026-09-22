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
    from .ancestor_reference import AncestorReference
    from .category import Category

@dataclass
class CategorySuggestion(AdditionalDataHolder, Parsable):
    """
    This type contains information about a suggested category tree leaf node that corresponds to keywords provided in the request. It includes details about each of the category's ancestor nodes extending up to the root of the category tree.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Contains details about the suggested category.
    category: Optional[Category] = None
    # An ordered list of category references that describes the location of the suggested category in the specified category tree. The list identifies the category's ancestry as a sequence of parent nodes, from the current node's immediate parent to the root node of the category tree.<br><br><span class="tablenote"> <strong>Note:</strong> The root node of a full default category tree includes <b>categoryId</b> and <b>categoryName</b> fields, but their values should not be relied upon. They provide no useful information for application development.</span>
    category_tree_node_ancestors: Optional[list[AncestorReference]] = None
    # The absolute level of the category tree node in the hierarchy of its category tree.<br><br><span class="tablenote"> <strong>Note:</strong> The root node of any full category tree is always at level <code><b>0</b></code>.</span>
    category_tree_node_level: Optional[int] = None
    # This field is reserved for internal or future use.
    relevancy: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CategorySuggestion:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CategorySuggestion
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CategorySuggestion()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .ancestor_reference import AncestorReference
        from .category import Category

        from .ancestor_reference import AncestorReference
        from .category import Category

        fields: dict[str, Callable[[Any], None]] = {
            "category": lambda n : setattr(self, 'category', n.get_object_value(Category)),
            "categoryTreeNodeAncestors": lambda n : setattr(self, 'category_tree_node_ancestors', n.get_collection_of_object_values(AncestorReference)),
            "categoryTreeNodeLevel": lambda n : setattr(self, 'category_tree_node_level', n.get_int_value()),
            "relevancy": lambda n : setattr(self, 'relevancy', n.get_str_value()),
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
        writer.write_object_value("category", self.category)
        writer.write_collection_of_object_values("categoryTreeNodeAncestors", self.category_tree_node_ancestors)
        writer.write_int_value("categoryTreeNodeLevel", self.category_tree_node_level)
        writer.write_str_value("relevancy", self.relevancy)
        writer.write_additional_data_value(self.additional_data)
    

