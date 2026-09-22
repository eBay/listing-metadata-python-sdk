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
    from .aspect_advanced_data_type_enum import AspectAdvancedDataTypeEnum
    from .aspect_applicable_to_enum import AspectApplicableToEnum
    from .aspect_data_type_enum import AspectDataTypeEnum
    from .aspect_mode_enum import AspectModeEnum
    from .aspect_usage_enum import AspectUsageEnum
    from .item_to_aspect_cardinality_enum import ItemToAspectCardinalityEnum

@dataclass
class AspectConstraint(AdditionalDataHolder, Parsable):
    """
    This type contains information about the formatting, occurrence, and support of an aspect.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Indicates additional data type requirements for the aspect. For example, <code>NUMERIC_RANGE</code> indicates that the aspect value must be in numeric range format.<br><br><span class="tablenote"> <strong>Note:</strong> Currently only <code>NUMERIC_RANGE</code> is supported.</span>
    aspect_advanced_data_type: Optional[AspectAdvancedDataTypeEnum] = None
    # This value indicates if the aspect identified by the <b>aspects.localizedAspectName</b> field is a product aspect (relevant to catalog products in the category) or an item/instance aspect, which is an aspect whose value will vary based on a particular instance of the product.
    aspect_applicable_to: Optional[list[AspectApplicableToEnum]] = None
    # The data type of this aspect.
    aspect_data_type: Optional[AspectDataTypeEnum] = None
    # A value of <code>true</code> indicates that this aspect can be used to help identify item variations.
    aspect_enabled_for_variations: Optional[bool] = None
    # <i>Returned only if</i> the value of <b>aspectDataType</b> identifies a data type that requires specific formatting. Currently, this field provides formatting hints as follows: <ul> <li><b>DATE</b>: <code>YYYY</code>, <code>YYYYMM</code>, <code>YYYYMMDD</code></li> <li><b>NUMBER</b>: <code>int32</code>, <code>double</code></li> </ul>
    aspect_format: Optional[str] = None
    # The maximum length of the item/instance aspect's value. The seller must make sure not to exceed this length when specifying the instance aspect's value for a product. This field is only returned for instance aspects.
    aspect_max_length: Optional[int] = None
    # The manner in which values of this aspect must be specified by the seller (as free text or by selecting from available options). 
    aspect_mode: Optional[AspectModeEnum] = None
    # A value of <code>true</code> indicates that this aspect is required when offering items in the specified category.
    aspect_required: Optional[bool] = None
    # The enumeration value returned in this field will indicate if the corresponding aspect is recommended or optional.<br><br><span class="tablenote"> <strong>Note:</strong> This field is always returned, even for hard-mandated/required aspects (where <strong>aspectRequired</strong>: <code>true</code>). The value returned for required aspects will be <code>RECOMMENDED</code>, but they are actually required and a seller will be blocked from listing or revising an item without these aspects. </span>
    aspect_usage: Optional[AspectUsageEnum] = None
    # The expected date after which the aspect will be required.<br><br><span class="tablenote"> <strong>Note:</strong> The value returned in this field specifies only an approximate date, which may not reflect the actual date after which the aspect is required.</span>
    expected_required_by_date: Optional[str] = None
    # Indicates whether this aspect can accept single or multiple values for items in the specified category.<br><br><span class="tablenote"> <strong>Note:</strong> Up to 30 values can be supplied for aspects that accept multiple values.</span>
    item_to_aspect_cardinality: Optional[ItemToAspectCardinalityEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AspectConstraint:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AspectConstraint
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AspectConstraint()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .aspect_advanced_data_type_enum import AspectAdvancedDataTypeEnum
        from .aspect_applicable_to_enum import AspectApplicableToEnum
        from .aspect_data_type_enum import AspectDataTypeEnum
        from .aspect_mode_enum import AspectModeEnum
        from .aspect_usage_enum import AspectUsageEnum
        from .item_to_aspect_cardinality_enum import ItemToAspectCardinalityEnum

        from .aspect_advanced_data_type_enum import AspectAdvancedDataTypeEnum
        from .aspect_applicable_to_enum import AspectApplicableToEnum
        from .aspect_data_type_enum import AspectDataTypeEnum
        from .aspect_mode_enum import AspectModeEnum
        from .aspect_usage_enum import AspectUsageEnum
        from .item_to_aspect_cardinality_enum import ItemToAspectCardinalityEnum

        fields: dict[str, Callable[[Any], None]] = {
            "aspectAdvancedDataType": lambda n : setattr(self, 'aspect_advanced_data_type', n.get_enum_value(AspectAdvancedDataTypeEnum)),
            "aspectApplicableTo": lambda n : setattr(self, 'aspect_applicable_to', n.get_collection_of_enum_values(AspectApplicableToEnum)),
            "aspectDataType": lambda n : setattr(self, 'aspect_data_type', n.get_enum_value(AspectDataTypeEnum)),
            "aspectEnabledForVariations": lambda n : setattr(self, 'aspect_enabled_for_variations', n.get_bool_value()),
            "aspectFormat": lambda n : setattr(self, 'aspect_format', n.get_str_value()),
            "aspectMaxLength": lambda n : setattr(self, 'aspect_max_length', n.get_int_value()),
            "aspectMode": lambda n : setattr(self, 'aspect_mode', n.get_enum_value(AspectModeEnum)),
            "aspectRequired": lambda n : setattr(self, 'aspect_required', n.get_bool_value()),
            "aspectUsage": lambda n : setattr(self, 'aspect_usage', n.get_enum_value(AspectUsageEnum)),
            "expectedRequiredByDate": lambda n : setattr(self, 'expected_required_by_date', n.get_str_value()),
            "itemToAspectCardinality": lambda n : setattr(self, 'item_to_aspect_cardinality', n.get_enum_value(ItemToAspectCardinalityEnum)),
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
        writer.write_enum_value("aspectAdvancedDataType", self.aspect_advanced_data_type)
        writer.write_collection_of_enum_values("aspectApplicableTo", self.aspect_applicable_to)
        writer.write_enum_value("aspectDataType", self.aspect_data_type)
        writer.write_bool_value("aspectEnabledForVariations", self.aspect_enabled_for_variations)
        writer.write_str_value("aspectFormat", self.aspect_format)
        writer.write_int_value("aspectMaxLength", self.aspect_max_length)
        writer.write_enum_value("aspectMode", self.aspect_mode)
        writer.write_bool_value("aspectRequired", self.aspect_required)
        writer.write_enum_value("aspectUsage", self.aspect_usage)
        writer.write_str_value("expectedRequiredByDate", self.expected_required_by_date)
        writer.write_enum_value("itemToAspectCardinality", self.item_to_aspect_cardinality)
        writer.write_additional_data_value(self.additional_data)
    

