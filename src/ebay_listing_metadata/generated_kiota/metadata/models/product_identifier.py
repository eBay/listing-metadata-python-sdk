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
class ProductIdentifier(AdditionalDataHolder, Parsable):
    """
    This type defines the supported product identifiers.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The EAN of the item, if applicable. EAN is the European Article Number, a barcode standard for retail product labeling primarily used outside of North America.
    ean: Optional[str] = None
    # The ePID (eBay Product Identifier) of the item, if applicable. ePID is a unique identifier used by eBay to track products in its catalog.<br><br>Use the <a href="/api-docs/commerce/catalog/resources/product/methods/getProduct" target="_blank ">getProduct</a> method of the Catalog API to retrieve the ePID of an item.
    epid: Optional[str] = None
    # The ISBN of the item, if applicable. ISBN is the International Standard Book Number, a unique identifier for books.
    isbn: Optional[str] = None
    # The product ID of the item, if applicable. The product ID is a general term for a unique identifier assigned to a product.
    product_id: Optional[str] = None
    # The UPC of the item, if applicable. UPC stands for Universal Product Code, a unique identifier for products, primarily in North America.
    upc: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ProductIdentifier:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ProductIdentifier
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ProductIdentifier()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "ean": lambda n : setattr(self, 'ean', n.get_str_value()),
            "epid": lambda n : setattr(self, 'epid', n.get_str_value()),
            "isbn": lambda n : setattr(self, 'isbn', n.get_str_value()),
            "productId": lambda n : setattr(self, 'product_id', n.get_str_value()),
            "upc": lambda n : setattr(self, 'upc', n.get_str_value()),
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
        writer.write_str_value("ean", self.ean)
        writer.write_str_value("epid", self.epid)
        writer.write_str_value("isbn", self.isbn)
        writer.write_str_value("productId", self.product_id)
        writer.write_str_value("upc", self.upc)
        writer.write_additional_data_value(self.additional_data)
    

