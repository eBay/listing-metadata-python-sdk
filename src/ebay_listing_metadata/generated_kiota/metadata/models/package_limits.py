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
class PackageLimits(AdditionalDataHolder, Parsable):
    """
    The packageLimits field is used to specify the physical constraints and measurement units of packages, ensuring compliance with various shipping requirements.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Unit of dimensional measurement, for example <code>INCH</code> or <code>CENTIMETER</code>. 
    dimension_unit: Optional[str] = None
    # The maximum girth allowed for a package shipped through the corresponding shipping service, as measured in units of <a href="/develop/api/sell/metadata_api#sell-metadata_api-shipping:marketplace-getshippingservices.packagelimits.dimensionunit">dimensionUnit</a>.
    max_girth: Optional[float] = None
    # The maximum height allowed for a package shipped through the corresponding shipping service, as measured in units of <a href="/develop/api/sell/metadata_api#sell-metadata_api-shipping:marketplace-getshippingservices.packagelimits.dimensionunit">dimensionUnit</a>.
    max_height: Optional[float] = None
    # The maximum length allowed for a package shipped through the corresponding shipping service, as measured in units of <a href="/develop/api/sell/metadata_api#sell-metadata_api-shipping:marketplace-getshippingservices.packagelimits.dimensionunit">dimensionUnit</a>.
    max_length: Optional[float] = None
    # The maximum weight allowed for a package shipped through the corresponding shipping service, as measured in units of <a href="/develop/api/sell/metadata_api#sell-metadata_api-shipping:marketplace-getshippingservices.packagelimits.weightunit">weightUnit</a>.
    max_weight: Optional[float] = None
    # The maximum width allowed for a package shipped through the corresponding shipping service, as measured in units of <a href="/develop/api/sell/metadata_api#sell-metadata_api-shipping:marketplace-getshippingservices.packagelimits.dimensionunit">dimensionUnit</a>.
    max_width: Optional[float] = None
    # The minimum girth allowed for a package shipped through the corresponding shipping service, as measured in units of <a href="/develop/api/sell/metadata_api#sell-metadata_api-shipping:marketplace-getshippingservices.packagelimits.dimensionunit">dimensionUnit</a>.
    min_girth: Optional[float] = None
    # The minimum height allowed for a package shipped through the corresponding shipping service, as measured in units of <a href="/develop/api/sell/metadata_api#sell-metadata_api-shipping:marketplace-getshippingservices.packagelimits.dimensionunit">dimensionUnit</a>.
    min_height: Optional[float] = None
    # The minimum length allowed for a package shipped through the corresponding shipping service, as measured in units of <a href="/develop/api/sell/metadata_api#sell-metadata_api-shipping:marketplace-getshippingservices.packagelimits.dimensionunit">dimensionUnit</a>.
    min_length: Optional[float] = None
    # The minimum weight allowed for a package shipped through the corresponding shipping service, as measured in units of <a href="/develop/api/sell/metadata_api#sell-metadata_api-shipping:marketplace-getshippingservices.packagelimits.weightunit">weightUnit</a>.
    min_weight: Optional[float] = None
    # The minimum width allowed for a package shipped through the corresponding shipping service, as measured in units of <a href="/develop/api/sell/metadata_api#sell-metadata_api-shipping:marketplace-getshippingservices.packagelimits.dimensionunit">dimensionUnit</a>.
    min_width: Optional[float] = None
    # Unit of weight measurement, for example <code>KILOGRAM</code> or <code>OUNCE</code>. 
    weight_unit: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PackageLimits:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PackageLimits
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PackageLimits()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "dimensionUnit": lambda n : setattr(self, 'dimension_unit', n.get_str_value()),
            "maxGirth": lambda n : setattr(self, 'max_girth', n.get_float_value()),
            "maxHeight": lambda n : setattr(self, 'max_height', n.get_float_value()),
            "maxLength": lambda n : setattr(self, 'max_length', n.get_float_value()),
            "maxWeight": lambda n : setattr(self, 'max_weight', n.get_float_value()),
            "maxWidth": lambda n : setattr(self, 'max_width', n.get_float_value()),
            "minGirth": lambda n : setattr(self, 'min_girth', n.get_float_value()),
            "minHeight": lambda n : setattr(self, 'min_height', n.get_float_value()),
            "minLength": lambda n : setattr(self, 'min_length', n.get_float_value()),
            "minWeight": lambda n : setattr(self, 'min_weight', n.get_float_value()),
            "minWidth": lambda n : setattr(self, 'min_width', n.get_float_value()),
            "weightUnit": lambda n : setattr(self, 'weight_unit', n.get_str_value()),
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
        writer.write_str_value("dimensionUnit", self.dimension_unit)
        writer.write_float_value("maxGirth", self.max_girth)
        writer.write_float_value("maxHeight", self.max_height)
        writer.write_float_value("maxLength", self.max_length)
        writer.write_float_value("maxWeight", self.max_weight)
        writer.write_float_value("maxWidth", self.max_width)
        writer.write_float_value("minGirth", self.min_girth)
        writer.write_float_value("minHeight", self.min_height)
        writer.write_float_value("minLength", self.min_length)
        writer.write_float_value("minWeight", self.min_weight)
        writer.write_float_value("minWidth", self.min_width)
        writer.write_str_value("weightUnit", self.weight_unit)
        writer.write_additional_data_value(self.additional_data)
    

