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
    from .payment_enum import PaymentEnum
    from .product_identifer_enabled_enum import ProductIdentiferEnabledEnum

@dataclass
class CategoryPolicy(AdditionalDataHolder, Parsable):
    """
    This type contains applicable policy metadata for the leaf categories returned for the marketplace.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # If this field is returned as true, the corresponding category supports immediate payment for listings. The immediate payment feature is applicable to fixed-price listings, to auction listings with the Buy It Now option enabled, and for a motor vehicle listing that requires an initial deposit. If the immediate payment feature is enabled for a listing, the buyer must pay immediately after clicking the 'Buy it Now' button. This field is only returned when true.
    auto_pay_enabled: Optional[bool] = None
    # If this field is returned as true, the corresponding category supports business-to-business (B2B) VAT listings. If this field is not present, the category does not support B2B VAT listings. This field is not returned when false. This feature is applicable to the eBay Germany (DE), Austria (AT), and Switzerland (CH) sites only.
    b2b_vat_enabled: Optional[bool] = None
    # The unique identifier of the eBay leaf category for which metadata is being returned.
    category_id: Optional[str] = None
    # The unique identifier of the category tree.
    category_tree_id: Optional[str] = None
    # This enumerated value indicates whether or not European Article Numbers (EANs) are supported/required when listing products in the category.
    ean_support: Optional[ProductIdentiferEnabledEnum] = None
    # If this field is returned as true, the corresponding category is no longer a valid eBay category on the site, and items may not be listed in this category. This field is not returned when false.
    expired: Optional[bool] = None
    # If this field is returned as true, the category supports the listing of intangible goods or services.
    intangible_enabled: Optional[bool] = None
    # This enumerated value indicates whether or not International Standard Book Numbers (ISBNs) are supported/required when listing products in the specified category.
    isbn_support: Optional[ProductIdentiferEnabledEnum] = None
    # If this field (Lot Size Disabled) is returned as <code>true</code>, the corresponding category does not support lot listings. A lot listing is a listing that features multiple related items that must be purchased by one buyer in one transaction. <p>This field is only returned when <code>true</code> (not returned when false).</p>
    lsd: Optional[bool] = None
    # Indicates the Minimum Reserve Price for an auction listing in this category. If there is no Minimum Reserve Price, a value of 0.0 is returned in this field.
    minimum_reserve_price: Optional[float] = None
    # This field (Override Reserve Price Allowed) is returned as true if the eBay marketplace's default policy is to allow reserve prices for auction listings, but the corresponding category does not allow a reserve price. This field is not returned if the marketplace does not permit reserve prices.
    orpa: Optional[bool] = None
    # If this field (Override Reduce Reserve Allowed) is returned as <code>true</code>, the seller can reduce or remove a reserve price that had already been reduced for an active auction listing.
    orra: Optional[bool] = None
    # An array that indicates the acceptable offline payment methods that can be used when listing an item for sale in the corresponding category.
    payment_methods: Optional[list[PaymentEnum]] = None
    # If true, ReduceReserveAllowed indicates that all categories on the site allow the seller to reduce an item's reserve price. If false, this field is not returned in the response and all categories on the site do not normally allow sellers to reduce an item's reserve price. The Category ORRA (override reduce reserve price) field can override (or toggle) the reserve price reduction setting for a given category.
    reduce_reserve_allowed: Optional[bool] = None
    # This field indicates whether reserve prices are allowed for auction listings in this category. This field returns as true when the category supports reserve prices, or false if the eBay marketplace does not permit reserve prices or the category override blocks reserve prices (orpa is true).
    reserve_price_allowed: Optional[bool] = None
    # This enumerated value indicates whether or not the category on the specified eBay site supports the use of Universal Product Codes (UPCs) to help create a listing.
    upc_support: Optional[ProductIdentiferEnabledEnum] = None
    # When returned as <code>true</code>, this boolean indicates that the leaf category for the specified site is designated by eBay as a value category. Value categories can be used as a secondary category for a listing at no extra charge.
    value_category: Optional[bool] = None
    # If this field is returned as true, the corresponding category is an eBay virtual category, a category in which items may not be listed. This field is not returned when false.
    virtual: Optional[bool] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CategoryPolicy:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CategoryPolicy
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CategoryPolicy()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .payment_enum import PaymentEnum
        from .product_identifer_enabled_enum import ProductIdentiferEnabledEnum

        from .payment_enum import PaymentEnum
        from .product_identifer_enabled_enum import ProductIdentiferEnabledEnum

        fields: dict[str, Callable[[Any], None]] = {
            "autoPayEnabled": lambda n : setattr(self, 'auto_pay_enabled', n.get_bool_value()),
            "b2bVatEnabled": lambda n : setattr(self, 'b2b_vat_enabled', n.get_bool_value()),
            "categoryId": lambda n : setattr(self, 'category_id', n.get_str_value()),
            "categoryTreeId": lambda n : setattr(self, 'category_tree_id', n.get_str_value()),
            "eanSupport": lambda n : setattr(self, 'ean_support', n.get_enum_value(ProductIdentiferEnabledEnum)),
            "expired": lambda n : setattr(self, 'expired', n.get_bool_value()),
            "intangibleEnabled": lambda n : setattr(self, 'intangible_enabled', n.get_bool_value()),
            "isbnSupport": lambda n : setattr(self, 'isbn_support', n.get_enum_value(ProductIdentiferEnabledEnum)),
            "lsd": lambda n : setattr(self, 'lsd', n.get_bool_value()),
            "minimumReservePrice": lambda n : setattr(self, 'minimum_reserve_price', n.get_float_value()),
            "orpa": lambda n : setattr(self, 'orpa', n.get_bool_value()),
            "orra": lambda n : setattr(self, 'orra', n.get_bool_value()),
            "paymentMethods": lambda n : setattr(self, 'payment_methods', n.get_collection_of_enum_values(PaymentEnum)),
            "reduceReserveAllowed": lambda n : setattr(self, 'reduce_reserve_allowed', n.get_bool_value()),
            "reservePriceAllowed": lambda n : setattr(self, 'reserve_price_allowed', n.get_bool_value()),
            "upcSupport": lambda n : setattr(self, 'upc_support', n.get_enum_value(ProductIdentiferEnabledEnum)),
            "valueCategory": lambda n : setattr(self, 'value_category', n.get_bool_value()),
            "virtual": lambda n : setattr(self, 'virtual', n.get_bool_value()),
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
        writer.write_bool_value("autoPayEnabled", self.auto_pay_enabled)
        writer.write_bool_value("b2bVatEnabled", self.b2b_vat_enabled)
        writer.write_str_value("categoryId", self.category_id)
        writer.write_str_value("categoryTreeId", self.category_tree_id)
        writer.write_enum_value("eanSupport", self.ean_support)
        writer.write_bool_value("expired", self.expired)
        writer.write_bool_value("intangibleEnabled", self.intangible_enabled)
        writer.write_enum_value("isbnSupport", self.isbn_support)
        writer.write_bool_value("lsd", self.lsd)
        writer.write_float_value("minimumReservePrice", self.minimum_reserve_price)
        writer.write_bool_value("orpa", self.orpa)
        writer.write_bool_value("orra", self.orra)
        writer.write_collection_of_enum_values("paymentMethods", self.payment_methods)
        writer.write_bool_value("reduceReserveAllowed", self.reduce_reserve_allowed)
        writer.write_bool_value("reservePriceAllowed", self.reserve_price_allowed)
        writer.write_enum_value("upcSupport", self.upc_support)
        writer.write_bool_value("valueCategory", self.value_category)
        writer.write_bool_value("virtual", self.virtual)
        writer.write_additional_data_value(self.additional_data)
    

