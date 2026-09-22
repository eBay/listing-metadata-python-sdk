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
    from .ad_format_enabled_enum import AdFormatEnabledEnum
    from .classified_ad_best_offer_enabled_enum import ClassifiedAdBestOfferEnabledEnum
    from .classified_ad_payment_method_enabled_enum import ClassifiedAdPaymentMethodEnabledEnum

@dataclass
class ClassifiedAdPolicy(AdditionalDataHolder, Parsable):
    """
    This type provides fields that contain applicable Classified Ad policy metadata for the leaf categories returned for the marketplace.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This enumerated value indicates the type or status of available Classified Ad formats for this category.
    ad_format_enabled: Optional[AdFormatEnabledEnum] = None
    # The unique identifier of the eBay leaf category for which metadata is being returned.
    category_id: Optional[str] = None
    # The unique identifier of the category tree.
    category_tree_id: Optional[str] = None
    # Indicates whether the category supports the Best Offer Automatic Accept feature for Classified Ad listings.
    classified_ad_auto_accept_enabled: Optional[bool] = None
    # Indicates whether the category supports the Best Offer Automatic Reject feature for Classified Ad listings.
    classified_ad_auto_decline_enabled: Optional[bool] = None
    # This enumerated value indicates if Best Offer is enabled, disabled, or required for Classified Ad listings in this category.
    classified_ad_best_offer_enabled: Optional[ClassifiedAdBestOfferEnabledEnum] = None
    # Indicates whether this category supports including a company name in the seller's contact information. This element is for For Sale By Owner listings.
    classified_ad_company_name_enabled: Optional[bool] = None
    # Indicates whether this category supports including an address in the seller's contact information. This element is for For Sale By Owner listings.
    classified_ad_contact_by_address_enabled: Optional[bool] = None
    # Indicates whether most categories support including an email address in the seller's contact information.
    classified_ad_contact_by_email_enabled: Optional[bool] = None
    # Indicates whether most categories support including a phone number in the seller's contact information.
    classified_ad_contact_by_phone_enabled: Optional[bool] = None
    # Indicates whether counter offers are allowed on Best Offers for most categories.
    classified_ad_counter_offer_enabled: Optional[bool] = None
    # This enumerated value indicates support for the payment method being displayed to the user for the category. Even if enabled, checkout may or may not be enabled.
    classified_ad_payment_method_enabled: Optional[ClassifiedAdPaymentMethodEnabledEnum] = None
    # Indicates how many contact phone numbers can be specified in contact information for the category. This element is for <b>For Sale By Owner</b> listings.
    classified_ad_phone_count: Optional[int] = None
    # Indicates if shipping methods can be specified and displayed in the <b>View Item</b> page for the category.
    classified_ad_shipping_method_enabled: Optional[bool] = None
    # Indicates how many street addresses can be specified in contact information for the category. This element is for <b>For Sale By Owner</b> listings.
    classified_ad_street_count: Optional[int] = None
    # Indicates whether this category supports seller-level contact information for Classified Ad listings.
    seller_contact_details_enabled: Optional[bool] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ClassifiedAdPolicy:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ClassifiedAdPolicy
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ClassifiedAdPolicy()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .ad_format_enabled_enum import AdFormatEnabledEnum
        from .classified_ad_best_offer_enabled_enum import ClassifiedAdBestOfferEnabledEnum
        from .classified_ad_payment_method_enabled_enum import ClassifiedAdPaymentMethodEnabledEnum

        from .ad_format_enabled_enum import AdFormatEnabledEnum
        from .classified_ad_best_offer_enabled_enum import ClassifiedAdBestOfferEnabledEnum
        from .classified_ad_payment_method_enabled_enum import ClassifiedAdPaymentMethodEnabledEnum

        fields: dict[str, Callable[[Any], None]] = {
            "adFormatEnabled": lambda n : setattr(self, 'ad_format_enabled', n.get_enum_value(AdFormatEnabledEnum)),
            "categoryId": lambda n : setattr(self, 'category_id', n.get_str_value()),
            "categoryTreeId": lambda n : setattr(self, 'category_tree_id', n.get_str_value()),
            "classifiedAdAutoAcceptEnabled": lambda n : setattr(self, 'classified_ad_auto_accept_enabled', n.get_bool_value()),
            "classifiedAdAutoDeclineEnabled": lambda n : setattr(self, 'classified_ad_auto_decline_enabled', n.get_bool_value()),
            "classifiedAdBestOfferEnabled": lambda n : setattr(self, 'classified_ad_best_offer_enabled', n.get_enum_value(ClassifiedAdBestOfferEnabledEnum)),
            "classifiedAdCompanyNameEnabled": lambda n : setattr(self, 'classified_ad_company_name_enabled', n.get_bool_value()),
            "classifiedAdContactByAddressEnabled": lambda n : setattr(self, 'classified_ad_contact_by_address_enabled', n.get_bool_value()),
            "classifiedAdContactByEmailEnabled": lambda n : setattr(self, 'classified_ad_contact_by_email_enabled', n.get_bool_value()),
            "classifiedAdContactByPhoneEnabled": lambda n : setattr(self, 'classified_ad_contact_by_phone_enabled', n.get_bool_value()),
            "classifiedAdCounterOfferEnabled": lambda n : setattr(self, 'classified_ad_counter_offer_enabled', n.get_bool_value()),
            "classifiedAdPaymentMethodEnabled": lambda n : setattr(self, 'classified_ad_payment_method_enabled', n.get_enum_value(ClassifiedAdPaymentMethodEnabledEnum)),
            "classifiedAdPhoneCount": lambda n : setattr(self, 'classified_ad_phone_count', n.get_int_value()),
            "classifiedAdShippingMethodEnabled": lambda n : setattr(self, 'classified_ad_shipping_method_enabled', n.get_bool_value()),
            "classifiedAdStreetCount": lambda n : setattr(self, 'classified_ad_street_count', n.get_int_value()),
            "sellerContactDetailsEnabled": lambda n : setattr(self, 'seller_contact_details_enabled', n.get_bool_value()),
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
        writer.write_enum_value("adFormatEnabled", self.ad_format_enabled)
        writer.write_str_value("categoryId", self.category_id)
        writer.write_str_value("categoryTreeId", self.category_tree_id)
        writer.write_bool_value("classifiedAdAutoAcceptEnabled", self.classified_ad_auto_accept_enabled)
        writer.write_bool_value("classifiedAdAutoDeclineEnabled", self.classified_ad_auto_decline_enabled)
        writer.write_enum_value("classifiedAdBestOfferEnabled", self.classified_ad_best_offer_enabled)
        writer.write_bool_value("classifiedAdCompanyNameEnabled", self.classified_ad_company_name_enabled)
        writer.write_bool_value("classifiedAdContactByAddressEnabled", self.classified_ad_contact_by_address_enabled)
        writer.write_bool_value("classifiedAdContactByEmailEnabled", self.classified_ad_contact_by_email_enabled)
        writer.write_bool_value("classifiedAdContactByPhoneEnabled", self.classified_ad_contact_by_phone_enabled)
        writer.write_bool_value("classifiedAdCounterOfferEnabled", self.classified_ad_counter_offer_enabled)
        writer.write_enum_value("classifiedAdPaymentMethodEnabled", self.classified_ad_payment_method_enabled)
        writer.write_int_value("classifiedAdPhoneCount", self.classified_ad_phone_count)
        writer.write_bool_value("classifiedAdShippingMethodEnabled", self.classified_ad_shipping_method_enabled)
        writer.write_int_value("classifiedAdStreetCount", self.classified_ad_street_count)
        writer.write_bool_value("sellerContactDetailsEnabled", self.seller_contact_details_enabled)
        writer.write_additional_data_value(self.additional_data)
    

