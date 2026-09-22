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
    from .package_limits import PackageLimits

@dataclass
class ShippingService(AdditionalDataHolder, Parsable):
    """
    This type provides applicable shipping service metadata.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This field returns the localized name of the shipping service.
    description: Optional[str] = None
    # A value of <code>true</code> indicates that the shipping service is international. An international shipping service option is required if an item is being shipped from one country (origin) to another (destination).
    international_service: Optional[bool] = None
    # This value indicates the maximum number of business days that it takes the <b>shippingCarrier</b> to ship an item using the corresponding <b>shippingService</b>. 
    max_shipping_time: Optional[int] = None
    # This value indicates the minimum number of business days that it takes the <b>shippingCarrier</b> to ship an item using the corresponding <b>shippingService</b>. 
    min_shipping_time: Optional[int] = None
    # This container provides name-value pairs that specify physical constraints and measurement units of packages for the <b>shippingCarrier</b> and the corresponding <b>shippingService</b>. An empty container is returned if the shipping service does not have any package limits defined.
    package_limits: Optional[PackageLimits] = None
    # The code for the shipping carrier returned, for example, <code>UPS</code>, <code>FedEx</code>, and <code>USPS</code>.
    shipping_carrier: Optional[str] = None
    # The shipping category of the shipping service including:  <code>ECONOMY</code>, <code>STANDARD</code>, <code>EXPEDITED</code>, <code>ONE_DAY</code>, <code>PICKUP</code>, and other similar categories.
    shipping_category: Optional[str] = None
    # A list of shipping cost types that this shipping service option supports. For example, <code>FLAT_RATE</code>, <code>CALCULATED</code>, and <code>FREIGHT</code>.
    shipping_cost_types: Optional[list[str]] = None
    # The name of the shipping service. The shipping service named here can only be used in listings or in business policies if <b>validForSellingFlow</b> is <code>true</code>. The value returned in this field is used in listing APIs and business policies to set the shipping service.
    shipping_service: Optional[str] = None
    # A value of <code>true</code> indicates that the <b>shippingService</b> can be set as an available shipping service in the listing or through the fulfillment business policy.
    valid_for_selling_flow: Optional[bool] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ShippingService:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ShippingService
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ShippingService()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .package_limits import PackageLimits

        from .package_limits import PackageLimits

        fields: dict[str, Callable[[Any], None]] = {
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "internationalService": lambda n : setattr(self, 'international_service', n.get_bool_value()),
            "maxShippingTime": lambda n : setattr(self, 'max_shipping_time', n.get_int_value()),
            "minShippingTime": lambda n : setattr(self, 'min_shipping_time', n.get_int_value()),
            "packageLimits": lambda n : setattr(self, 'package_limits', n.get_object_value(PackageLimits)),
            "shippingCarrier": lambda n : setattr(self, 'shipping_carrier', n.get_str_value()),
            "shippingCategory": lambda n : setattr(self, 'shipping_category', n.get_str_value()),
            "shippingCostTypes": lambda n : setattr(self, 'shipping_cost_types', n.get_collection_of_primitive_values(str)),
            "shippingService": lambda n : setattr(self, 'shipping_service', n.get_str_value()),
            "validForSellingFlow": lambda n : setattr(self, 'valid_for_selling_flow', n.get_bool_value()),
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
        writer.write_bool_value("internationalService", self.international_service)
        writer.write_int_value("maxShippingTime", self.max_shipping_time)
        writer.write_int_value("minShippingTime", self.min_shipping_time)
        writer.write_object_value("packageLimits", self.package_limits)
        writer.write_str_value("shippingCarrier", self.shipping_carrier)
        writer.write_str_value("shippingCategory", self.shipping_category)
        writer.write_collection_of_primitive_values("shippingCostTypes", self.shipping_cost_types)
        writer.write_str_value("shippingService", self.shipping_service)
        writer.write_bool_value("validForSellingFlow", self.valid_for_selling_flow)
        writer.write_additional_data_value(self.additional_data)
    

