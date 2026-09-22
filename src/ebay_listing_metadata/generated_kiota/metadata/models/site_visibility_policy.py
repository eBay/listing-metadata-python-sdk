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

@dataclass
class SiteVisibilityPolicy(AdditionalDataHolder, Parsable):
    """
    A type that contains eBay international cross border trade policy metadata fields.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The unique identifier of the eBay leaf category for which metadata is being returned.
    category_id: Optional[str] = None
    # The unique identifier of the category tree.
    category_tree_id: Optional[str] = None
    # If <code>true</code>, the category supports specifying that listings of a seller on the UK marketplace can pass in Australia as a value in a <CrossBorderTrade> field to expose that item on the eBay Australia site (ebay.com.au). For more information, see <a href="/api-docs/user-guides/static/trading-user-guide/cross-border-trading.html"  target="_blank">Cross-border trading</a>.
    cross_border_trade_australia_enabled: Optional[bool] = None
    # If <code>true</code>, the category supports specifying that listings of a seller on the US or Canada marketplaces can pass in UK as a value in a <CrossBorderTrade> field to expose that item on the eBay UK (ebay.co.uk) and eBay IE (ebay.ie) sites. For more information, see <a href="/api-docs/user-guides/static/trading-user-guide/cross-border-trading.html"  target="_blank">Cross-border trading</a>.
    cross_border_trade_g_b_enabled: Optional[bool] = None
    # If <code>true</code>, the category supports specifying that listings of a seller on the US or Canada marketplaces can pass in North America as a value in a <CrossBorderTrade> field to expose that item on the eBay US (ebay.com) and eBay Canada (ebay.ca) sites (English). For more information, see <a href="/api-docs/user-guides/static/trading-user-guide/cross-border-trading.html"  target="_blank">Cross-border trading</a>. 
    cross_border_trade_north_america_enabled: Optional[bool] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SiteVisibilityPolicy:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SiteVisibilityPolicy
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SiteVisibilityPolicy()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "categoryId": lambda n : setattr(self, 'category_id', n.get_str_value()),
            "categoryTreeId": lambda n : setattr(self, 'category_tree_id', n.get_str_value()),
            "crossBorderTradeAustraliaEnabled": lambda n : setattr(self, 'cross_border_trade_australia_enabled', n.get_bool_value()),
            "crossBorderTradeGBEnabled": lambda n : setattr(self, 'cross_border_trade_g_b_enabled', n.get_bool_value()),
            "crossBorderTradeNorthAmericaEnabled": lambda n : setattr(self, 'cross_border_trade_north_america_enabled', n.get_bool_value()),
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
        writer.write_bool_value("crossBorderTradeAustraliaEnabled", self.cross_border_trade_australia_enabled)
        writer.write_bool_value("crossBorderTradeGBEnabled", self.cross_border_trade_g_b_enabled)
        writer.write_bool_value("crossBorderTradeNorthAmericaEnabled", self.cross_border_trade_north_america_enabled)
        writer.write_additional_data_value(self.additional_data)
    

