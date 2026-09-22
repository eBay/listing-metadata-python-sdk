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
    from .amount import Amount
    from .listing_type_enum import ListingTypeEnum

@dataclass
class MinimumListingPricePoliciesType(AdditionalDataHolder, Parsable):
    """
    This type defines the minimum starting prices for the supported types of eBay listings.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The description of the listing type for which the pricing data is intended.
    description: Optional[str] = None
    # This enum value indicates the listing type for which minimum starting price policies are being returned.<br><br><span class="tablenote"><b>Note:</b> The only applicable values for this method are <code>AUCTION</code> and <code>FIXED_PRICE_ITEM</code>.</span>
    listing_type: Optional[ListingTypeEnum] = None
    # The minimum percentage value that a Buy It Now price for an auction listing must be above the starting bid price.
    min_buy_it_now_price_percent: Optional[str] = None
    # For auction listings, this field indicates the lowest dollar value that can be set for the item's starting bid.<br><br>For fixed-price listings, this field indicates the lower dollar value that can be set for the item's sale price.
    start_price: Optional[Amount] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> MinimumListingPricePoliciesType:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: MinimumListingPricePoliciesType
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return MinimumListingPricePoliciesType()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .listing_type_enum import ListingTypeEnum

        from .amount import Amount
        from .listing_type_enum import ListingTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "listingType": lambda n : setattr(self, 'listing_type', n.get_enum_value(ListingTypeEnum)),
            "minBuyItNowPricePercent": lambda n : setattr(self, 'min_buy_it_now_price_percent', n.get_str_value()),
            "startPrice": lambda n : setattr(self, 'start_price', n.get_object_value(Amount)),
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
        writer.write_str_value("description", self.description)
        writer.write_enum_value("listingType", self.listing_type)
        writer.write_str_value("minBuyItNowPricePercent", self.min_buy_it_now_price_percent)
        writer.write_object_value("startPrice", self.start_price)
        writer.write_additional_data_value(self.additional_data)
    

