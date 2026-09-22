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
class Product(AdditionalDataHolder, Parsable):
    """
    This type contains the full details of a specified product, including information about the product's identifiers, product images, aspects, and categories.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This array is returned if the category product has additional images besides the primary image returned in the <strong>image</strong> container.
    additional_images: Optional[list[Image]] = None
    # Contains an array of the category aspects and their values that are associated with this product.
    aspects: Optional[list[Aspect]] = None
    # The manufacturer's brand name for this product.
    brand: Optional[str] = None
    # The number of distinct motor vehicles that are compatible with the product.<br><br>This field is only applicable for and will only be returned for Parts & Accessory products on the eBay US Motors marketplace.
    compatibility_count: Optional[int] = None
    # The rich description of this product, which might contain HTML.
    description: Optional[str] = None
    # A list of all European Article Numbers (EANs) that identify this product.
    ean: Optional[list[str]] = None
    # The eBay product ID of this product.
    epid: Optional[str] = None
    # A list of all GTINs that identify this product. Currently this can include EAN, ISBN, and UPC identifier types.
    gtin: Optional[list[str]] = None
    # Contains information about the primary image of this product. For more images of this product, see the <strong>additionalImages</strong> container.
    image: Optional[Image] = None
    # A list of all International Standard Book Numbers (ISBNs) that identify this product. 
    isbn: Optional[list[str]] = None
    # A list of all MPN values that the manufacturer uses to identify this product.
    mpn: Optional[list[str]] = None
    # A list of category IDs (other than the value of <strong>primaryCategoryId</strong>) for all the leaf categories to which this product might belong.
    other_applicable_category_ids: Optional[list[str]] = None
    # The identifier of the leaf category that eBay recommends using to list this product, based on previous listings of similar products. Products in the eBay catalog are not automatically associated with any particular category, but using an inappropriate category can make it difficult for prospective buyers to find the product. For other possible categories that might be used, see <strong>otherApplicableCategoryIds</strong>.
    primary_category_id: Optional[str] = None
    # The URL for this product's eBay product page.
    product_web_url: Optional[str] = None
    # The title of this product on eBay.
    title: Optional[str] = None
    # A list of Universal Product Codes (UPCs) that identify this product.
    upc: Optional[list[str]] = None
    # The current version number of this product record in the catalog.
    version: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Product:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Product
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Product()
    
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
            "compatibilityCount": lambda n : setattr(self, 'compatibility_count', n.get_int_value()),
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "ean": lambda n : setattr(self, 'ean', n.get_collection_of_primitive_values(str)),
            "epid": lambda n : setattr(self, 'epid', n.get_str_value()),
            "gtin": lambda n : setattr(self, 'gtin', n.get_collection_of_primitive_values(str)),
            "image": lambda n : setattr(self, 'image', n.get_object_value(Image)),
            "isbn": lambda n : setattr(self, 'isbn', n.get_collection_of_primitive_values(str)),
            "mpn": lambda n : setattr(self, 'mpn', n.get_collection_of_primitive_values(str)),
            "otherApplicableCategoryIds": lambda n : setattr(self, 'other_applicable_category_ids', n.get_collection_of_primitive_values(str)),
            "primaryCategoryId": lambda n : setattr(self, 'primary_category_id', n.get_str_value()),
            "productWebUrl": lambda n : setattr(self, 'product_web_url', n.get_str_value()),
            "title": lambda n : setattr(self, 'title', n.get_str_value()),
            "upc": lambda n : setattr(self, 'upc', n.get_collection_of_primitive_values(str)),
            "version": lambda n : setattr(self, 'version', n.get_str_value()),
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
        writer.write_int_value("compatibilityCount", self.compatibility_count)
        writer.write_str_value("description", self.description)
        writer.write_collection_of_primitive_values("ean", self.ean)
        writer.write_str_value("epid", self.epid)
        writer.write_collection_of_primitive_values("gtin", self.gtin)
        writer.write_object_value("image", self.image)
        writer.write_collection_of_primitive_values("isbn", self.isbn)
        writer.write_collection_of_primitive_values("mpn", self.mpn)
        writer.write_collection_of_primitive_values("otherApplicableCategoryIds", self.other_applicable_category_ids)
        writer.write_str_value("primaryCategoryId", self.primary_category_id)
        writer.write_str_value("productWebUrl", self.product_web_url)
        writer.write_str_value("title", self.title)
        writer.write_collection_of_primitive_values("upc", self.upc)
        writer.write_str_value("version", self.version)
        writer.write_additional_data_value(self.additional_data)
    

