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
    from .aspect import Aspect
    from .image import Image

@dataclass
class ProductSummary(AdditionalDataHolder, Parsable):
    """
    This type contains a summary of a specified product. The product summary includes information about the product's identifiers, product images, aspects, and the <strong>getProduct</strong> URL for retrieving the product details.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This array is returned if the category product has additional images besides the primary image returned in the <strong>image</strong> container.
    additional_images: Optional[list[Image]] = None
    # Contains an array of the category aspects and their values that are associated with this product.
    aspects: Optional[list[Aspect]] = None
    # The manufacturer's brand name for this product.
    brand: Optional[str] = None
    # A list of all European Article Numbers (EANs) that identify this product.
    ean: Optional[list[str]] = None
    # The eBay product ID of this product.
    epid: Optional[str] = None
    # A list of all GTINs that identify this product. This includes all of the values returned in the <strong>ean</strong>, <strong>isbn</strong>, and <strong>upc</strong> fields.
    gtin: Optional[list[str]] = None
    # Contains information about the primary image of this product. For more images of this product, see the <strong>additionalImages</strong> container.
    image: Optional[Image] = None
    # A list of all International Standard Book Numbers (ISBNs) that identify this product.
    isbn: Optional[list[str]] = None
    # A list of all Manufacturer Product Number (MPN) values that the manufacturer uses to identify this product.
    mpn: Optional[list[str]] = None
    # The URI of the <strong>getProduct</strong> call request that retrieves this product's details.
    product_href: Optional[str] = None
    # The URL for this product's eBay product page.
    product_web_url: Optional[str] = None
    # The title of this product on eBay.
    title: Optional[str] = None
    # A list of Universal Product Codes (UPCs) that identify this product.
    upc: Optional[list[str]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ProductSummary:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ProductSummary
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ProductSummary()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .aspect import Aspect
        from .image import Image

        from .aspect import Aspect
        from .image import Image

        fields: dict[str, Callable[[Any], None]] = {
            "additionalImages": lambda n : setattr(self, 'additional_images', n.get_collection_of_object_values(Image)),
            "aspects": lambda n : setattr(self, 'aspects', n.get_collection_of_object_values(Aspect)),
            "brand": lambda n : setattr(self, 'brand', n.get_str_value()),
            "ean": lambda n : setattr(self, 'ean', n.get_collection_of_primitive_values(str)),
            "epid": lambda n : setattr(self, 'epid', n.get_str_value()),
            "gtin": lambda n : setattr(self, 'gtin', n.get_collection_of_primitive_values(str)),
            "image": lambda n : setattr(self, 'image', n.get_object_value(Image)),
            "isbn": lambda n : setattr(self, 'isbn', n.get_collection_of_primitive_values(str)),
            "mpn": lambda n : setattr(self, 'mpn', n.get_collection_of_primitive_values(str)),
            "productHref": lambda n : setattr(self, 'product_href', n.get_str_value()),
            "productWebUrl": lambda n : setattr(self, 'product_web_url', n.get_str_value()),
            "title": lambda n : setattr(self, 'title', n.get_str_value()),
            "upc": lambda n : setattr(self, 'upc', n.get_collection_of_primitive_values(str)),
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
        writer.write_collection_of_object_values("additionalImages", self.additional_images)
        writer.write_collection_of_object_values("aspects", self.aspects)
        writer.write_str_value("brand", self.brand)
        writer.write_collection_of_primitive_values("ean", self.ean)
        writer.write_str_value("epid", self.epid)
        writer.write_collection_of_primitive_values("gtin", self.gtin)
        writer.write_object_value("image", self.image)
        writer.write_collection_of_primitive_values("isbn", self.isbn)
        writer.write_collection_of_primitive_values("mpn", self.mpn)
        writer.write_str_value("productHref", self.product_href)
        writer.write_str_value("productWebUrl", self.product_web_url)
        writer.write_str_value("title", self.title)
        writer.write_collection_of_primitive_values("upc", self.upc)
        writer.write_additional_data_value(self.additional_data)
    

