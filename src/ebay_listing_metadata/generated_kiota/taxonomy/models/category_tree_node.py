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
    from .category import Category

@dataclass
class CategoryTreeNode(AdditionalDataHolder, Parsable):
    """
    This type contains information about all nodes of a category tree or subtree hierarchy, including and below the specified <b>Category</b>, down to the leaf nodes. It is a recursive structure.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Contains details about the current category tree node.
    category: Optional[Category] = None
    # The absolute level of the current category tree node in the hierarchy of its category tree.<br><br><span class="tablenote"> <strong>Note:</strong> The root node of any full category tree is always at level <code><b>0</b></code>. </span>
    category_tree_node_level: Optional[int] = None
    # An array of one or more category tree nodes that are the immediate children of the current category tree node, as well as their children, recursively down to the leaf nodes.<br><br><i>Returned only if</i> the current category tree node is not a leaf node (the value of <b>leafCategoryTreeNode</b> is <code>false</code>).
    child_category_tree_nodes: Optional[list[CategoryTreeNode]] = None
    # A value of <code>true</code> indicates that the current category tree node is a leaf node (it has no child nodes). A value of <code>false</code> indicates that the current node has one or more child nodes, which are identified by the <b>childCategoryTreeNodes</b> array.<br><br><i>Returned only if</i> the value of this field is <code>true</code>.
    leaf_category_tree_node: Optional[bool] = None
    # The href portion of the <b>getCategorySubtree</b> call that retrieves the subtree below the parent of this category tree node.<br><br><i>Not returned if</i> the current category tree node is the root node of its tree.
    parent_category_tree_node_href: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CategoryTreeNode:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CategoryTreeNode
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CategoryTreeNode()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .category import Category

        from .category import Category

        fields: dict[str, Callable[[Any], None]] = {
            "category": lambda n : setattr(self, 'category', n.get_object_value(Category)),
            "categoryTreeNodeLevel": lambda n : setattr(self, 'category_tree_node_level', n.get_int_value()),
            "childCategoryTreeNodes": lambda n : setattr(self, 'child_category_tree_nodes', n.get_collection_of_object_values(CategoryTreeNode)),
            "leafCategoryTreeNode": lambda n : setattr(self, 'leaf_category_tree_node', n.get_bool_value()),
            "parentCategoryTreeNodeHref": lambda n : setattr(self, 'parent_category_tree_node_href', n.get_str_value()),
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
        writer.write_int_value("categoryTreeNodeLevel", self.category_tree_node_level)
        writer.write_collection_of_object_values("childCategoryTreeNodes", self.child_category_tree_nodes)
        writer.write_bool_value("leafCategoryTreeNode", self.leaf_category_tree_node)
        writer.write_str_value("parentCategoryTreeNodeHref", self.parent_category_tree_node_href)
        writer.write_additional_data_value(self.additional_data)
    

