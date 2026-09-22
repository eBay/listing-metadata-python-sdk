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
    from .marketplace_id_enum import MarketplaceIdEnum

@dataclass
class CategoryTree(AdditionalDataHolder, Parsable):
    """
    This type contains information about all nodes of a specified eBay category tree.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # A list of one or more identifiers of the eBay marketplaces that use this category tree.
    applicable_marketplace_ids: Optional[list[MarketplaceIdEnum]] = None
    # The unique identifier of this eBay category tree.
    category_tree_id: Optional[str] = None
    # The version of this category tree. It's a good idea to cache this value for comparison so you can determine if this category tree has been modified in subsequent calls.
    category_tree_version: Optional[str] = None
    # Contains details of all nodes of the category tree hierarchy, starting with the root node and down to the leaf nodes. This is a recursive structure.<br><br><span class="tablenote"> <strong>Note:</strong> The root node of a full default category tree includes the <b>categoryId</b> field, but its value should not be relied upon. It provides no useful information for application development.</span>
    root_category_node: Optional[CategoryTreeNode] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CategoryTree:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CategoryTree
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CategoryTree()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .category_tree_node import CategoryTreeNode
        from .marketplace_id_enum import MarketplaceIdEnum

        from .category_tree_node import CategoryTreeNode
        from .marketplace_id_enum import MarketplaceIdEnum

        fields: dict[str, Callable[[Any], None]] = {
            "applicableMarketplaceIds": lambda n : setattr(self, 'applicable_marketplace_ids', n.get_collection_of_enum_values(MarketplaceIdEnum)),
            "categoryTreeId": lambda n : setattr(self, 'category_tree_id', n.get_str_value()),
            "categoryTreeVersion": lambda n : setattr(self, 'category_tree_version', n.get_str_value()),
            "rootCategoryNode": lambda n : setattr(self, 'root_category_node', n.get_object_value(CategoryTreeNode)),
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
        writer.write_collection_of_enum_values("applicableMarketplaceIds", self.applicable_marketplace_ids)
        writer.write_str_value("categoryTreeId", self.category_tree_id)
        writer.write_str_value("categoryTreeVersion", self.category_tree_version)
        writer.write_object_value("rootCategoryNode", self.root_category_node)
        writer.write_additional_data_value(self.additional_data)
    

