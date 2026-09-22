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
    from .category_tree_node import CategoryTreeNode

@dataclass
class CategorySubtree(AdditionalDataHolder, Parsable):
    """
    This type contains information about a particular subtree of a specified eBay category tree. A category subtree consists of a non-root node of the category tree, and all of its descendants down to the leaf nodes.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Contains details of all nodes of the category subtree hierarchy below a specified node. This is a recursive structure.
    category_subtree_node: Optional[CategoryTreeNode] = None
    # The unique identifier of the eBay category tree to which this subtree belongs.
    category_tree_id: Optional[str] = None
    # The version of the category tree identified by <b>categoryTreeId</b>. It's a good idea to cache this value for comparison so you can determine if this category tree has been modified in subsequent calls.
    category_tree_version: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CategorySubtree:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CategorySubtree
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CategorySubtree()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .category_tree_node import CategoryTreeNode

        from .category_tree_node import CategoryTreeNode

        fields: dict[str, Callable[[Any], None]] = {
            "categorySubtreeNode": lambda n : setattr(self, 'category_subtree_node', n.get_object_value(CategoryTreeNode)),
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
        writer.write_object_value("categorySubtreeNode", self.category_subtree_node)
        writer.write_str_value("categoryTreeId", self.category_tree_id)
        writer.write_str_value("categoryTreeVersion", self.category_tree_version)
        writer.write_additional_data_value(self.additional_data)
    

