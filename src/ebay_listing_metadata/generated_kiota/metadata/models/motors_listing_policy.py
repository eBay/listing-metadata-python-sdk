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
    from .geographic_exposure_enum import GeographicExposureEnum
    from .local_listing_distance import LocalListingDistance

@dataclass
class MotorsListingPolicy(AdditionalDataHolder, Parsable):
    """
    This type contains applicable motors listing policy metadata for the leaf categories returned for the marketplace.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The unique identifier of the eBay leaf category for which metadata is being returned.
    category_id: Optional[str] = None
    # The unique identifier of the category tree.
    category_tree_id: Optional[str] = None
    # This field is returned as <code>true</code> if the corresponding category supports the use of a deposit/down payment on a motor vehicle listing. In an AddItem call, the seller can configure a down payment for a motor vehicle listing using the PaymentDetails container.
    deposit_supported: Optional[bool] = None
    # Indicates whether or not eBay Motors Pro sellers can use classified ads in this category to sell their vehicles. This element is applicable for eBay Motors Pro users.
    ebay_motors_pro_ad_format_enabled: Optional[AdFormatEnabledEnum] = None
    # Indicates whether or not the category supports the Best Offer Auto Accept feature for eBay Motors Pro listings. This element is for eBay Motors Pro users.
    ebay_motors_pro_auto_accept_enabled: Optional[bool] = None
    # Indicates whether or not the category allows auto-decline for Best Offers for eBay Motors Classified Ad listings. This element is for eBay Motors Pro users.
    ebay_motors_pro_auto_decline_enabled: Optional[bool] = None
    # This enumerated value indicates whether or not Best Offer features are supported for eBay Motors Classified Ad listings in this category. This element is for eBay Motors Pro users.
    ebay_motors_pro_best_offer_enabled: Optional[ClassifiedAdBestOfferEnabledEnum] = None
    # Indicates whether this category supports including the company name in the seller's contact information. This element is for eBay Motors Pro users.
    ebay_motors_pro_company_name_enabled: Optional[bool] = None
    # Indicates whether this category supports including the address in the seller's contact information. This element is for eBay Motors Pro users.
    ebay_motors_pro_contact_by_address_enabled: Optional[bool] = None
    # Indicates whether this category supports including an email address in the seller's contact information. This element is for eBay Motors Pro users.
    ebay_motors_pro_contact_by_email_enabled: Optional[bool] = None
    # Indicates whether this category supports including the telephone in the seller's contact information. This element is for eBay Motors Pro users.
    ebay_motors_pro_contact_by_phone_enabled: Optional[bool] = None
    # Indicates whether counter offers are allowed on Best Offers for this category in an eBay Motors Classified Ad listing. This element is for eBay Motors Pro users.
    ebay_motors_pro_counter_offer_enabled: Optional[bool] = None
    # This enumerated value indicates whether this category supports that the payment method should be displayed to the user for this category in an eBay Motors Classified Ad listing. Even if enabled, checkout may or may not be enabled. This element is for eBay Motors Pro users.
    ebay_motors_pro_payment_method_check_out_enabled: Optional[ClassifiedAdPaymentMethodEnabledEnum] = None
    # Indicates the number of phone numbers that can be included through contact information for this category. This element is for eBay Motors Pro users.
    ebay_motors_pro_phone_count: Optional[int] = None
    # Indicates whether this category allows seller-level contact information for eBay Motors Classified Ad listings. A value of true means seller-level contact information is available for Classified Ad listings. This element is for eBay Motors Pro users.
    ebay_motors_pro_seller_contact_details_enabled: Optional[bool] = None
    # Indicates if shipping options should be displayed to the user for this category in an eBay Motors Classified Ad listing. This element is for eBay Motors Pro users.
    ebay_motors_pro_shipping_method_enabled: Optional[bool] = None
    # This field indicates the number of street addresses allowed in contact information for this category. This element is for eBay Motors Pro users.
    ebay_motors_pro_street_count: Optional[int] = None
    # If returned as <code>true</code>, this indicates the category supports the use of an eBay Product ID (e.g. ePID) to identify which motorcycles and/or scooters are compatible with a motor vehicle part or accessory. ePIDs can only be used to identify motorcycles and scooters on the Germany and UK sites.
    epid_supported: Optional[bool] = None
    # This field indicates whether or not the category supports the use of a K type to identify the cars and trucks compatible with a motor vehicle part or accessory. Only the AU, DE, ES, FR, IT, and UK marketplaces support the use of K types. See <a href="/api-docs/user-guides/static/trading-user-guide/manually-specify-compatibility.html#ktype" target="_blank">Compatibility by K type</a> for more information
    k_type_supported: Optional[bool] = None
    # This array shows the supported distances (in miles) for different types of Local Market subscription types in this category. Motor vehicle listings will be shown to buyers located within these proximities of the vehicle's location.
    local_listing_distances: Optional[list[LocalListingDistance]] = None
    # Specifies whether this category supports Motor Local Market Classified Ad listings.
    local_market_ad_format_enabled: Optional[AdFormatEnabledEnum] = None
    # Specifies whether this category supports auto-accept for Best Offers for Motors Local Market Classified Ads.
    local_market_auto_accept_enabled: Optional[bool] = None
    # Specifies whether this category supports auto-decline for Best Offers for Motors Local Market Classified Ads.
    local_market_auto_decline_enabled: Optional[bool] = None
    # Indicates if Best Offer is enabled/required for Motors Local Market Classified Ad listings in this category. 
    local_market_best_offer_enabled: Optional[ClassifiedAdBestOfferEnabledEnum] = None
    # Indicates whether the category supports the seller's company name being specified when using Motors Local Market classified ads.
    local_market_company_name_enabled: Optional[bool] = None
    # Indicates whether this category supports including the address in the seller's contact information.
    local_market_contact_by_address_enabled: Optional[bool] = None
    # Indicates whether the category supports including an email address in the seller's contact information. 
    local_market_contact_by_email_enabled: Optional[bool] = None
    # Indicates whether this category supports including the telephone in the seller's contact information.
    local_market_contact_by_phone_enabled: Optional[bool] = None
    # Indicates whether counter offers are allowed on Best Offers for this category for Motors Local Market Classified Ad listings.
    local_market_counter_offer_enabled: Optional[bool] = None
    # Indicates whether the category supports a seller creating a Motors Local Market listing without a subscription. This feature is only available to licensed vehicle dealers.
    local_market_non_subscription: Optional[bool] = None
    # Indicates if the payment method should be displayed to the user for this category in an Motors Local Market Classified Ad listing. Even if enabled, checkout may or may not be enabled.
    local_market_payment_method_check_out_enabled: Optional[ClassifiedAdPaymentMethodEnabledEnum] = None
    # Indicates the number of phone numbers that can be included through contact information for this category.
    local_market_phone_count: Optional[int] = None
    # Indicates whether the category supports the Premium level subscription Motors Local Market listings. This feature is only available to licensed vehicle dealers.
    local_market_premium_subscription: Optional[bool] = None
    # Indicates whether the category supports the Regular level subscription to Motors Local Market listings. This feature is only available to licensed vehicle dealers.
    local_market_regular_subscription: Optional[bool] = None
    # Specifies the whether this category allows seller-level contact information for Motors Local Market Classified Ad listings.
    local_market_seller_contact_details_enabled: Optional[bool] = None
    # Indicates if shipping methods should be displayed to the user for this category in an Motors Local Market Classified Ad listing. Even if enabled, checkout may or may not be enabled.
    local_market_shipping_method_enabled: Optional[bool] = None
    # Indicates whether the category supports the Specialty level subscription to Motors Local Market listings. This feature is only available to licensed vehicle dealers.
    local_market_speciality_subscription: Optional[bool] = None
    # Indicates which address option is enabled for the seller's contact information.
    local_market_street_count: Optional[int] = None
    # Indicates the maximum number of compatible applications allowed per item when adding or revising items with compatibilities provided at the most detailed granularity. For example, in Car and Truck Parts on the US site, the most granular application would include Year, Make, Model, Trim, and Engine.
    max_granular_fitment_count: Optional[int] = None
    # Indicates the maximum number of compatible applications allowed per item when adding or revising items. This is relevant for specifying parts compatibility by application manually only. See <a href="/api-docs/user-guides/static/trading-user-guide/manually-specify-compatibility.html" target="_blank">Specify parts compatibility manually</a> and <a href="/api-docs/sell/static/inventory/managing-product-compatibility.html" target="_blank">Managing product compatibility</a> for more information.
    max_item_compatibility: Optional[int] = None
    # Indicates the minimum number of required compatible applications for listing items. A value of <code>0</code> indicates it is not mandatory to specify parts compatibilities when listing.
    min_item_compatibility: Optional[int] = None
    # The value in this field indicates whether the category supports Motors Local Market listings if the seller does not have a vehicle subscription.
    non_subscription: Optional[GeographicExposureEnum] = None
    # The value in this field indicates whether the category supports Motors Local Market listings if the seller has a Premium vehicle subscription.
    premium_subscription: Optional[GeographicExposureEnum] = None
    # The value in this field indicates whether the category supports Motors Local Market listings if the seller has a Regular vehicle subscription.
    regular_subscription: Optional[GeographicExposureEnum] = None
    # This field is returned as <code>true</code> if the corresponding category supports the use of a seller-provided title for a motor vehicle listing on the US or Canada Motors marketplaces. A seller-provided title is a descriptive title, given by the seller, that appears below eBay's pre-filled listing title for the motor vehicle. Visually, the seller-provided title is similar to a subtitle on other types of eBay listings (non-vehicle). A seller-provided title can assist in helping buyers discover the vehicle.
    seller_provided_title_supported: Optional[bool] = None
    # The value in this field indicates whether the category supports Motors Local Market listings if the seller has a Specialty vehicle subscription.
    speciality_subscription: Optional[GeographicExposureEnum] = None
    # Indicates if Vehicle Identification Number is supported.
    vin_supported: Optional[bool] = None
    # Indicates if Vehicle Registration Mark is supported.
    vrm_supported: Optional[bool] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> MotorsListingPolicy:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: MotorsListingPolicy
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return MotorsListingPolicy()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .ad_format_enabled_enum import AdFormatEnabledEnum
        from .classified_ad_best_offer_enabled_enum import ClassifiedAdBestOfferEnabledEnum
        from .classified_ad_payment_method_enabled_enum import ClassifiedAdPaymentMethodEnabledEnum
        from .geographic_exposure_enum import GeographicExposureEnum
        from .local_listing_distance import LocalListingDistance

        from .ad_format_enabled_enum import AdFormatEnabledEnum
        from .classified_ad_best_offer_enabled_enum import ClassifiedAdBestOfferEnabledEnum
        from .classified_ad_payment_method_enabled_enum import ClassifiedAdPaymentMethodEnabledEnum
        from .geographic_exposure_enum import GeographicExposureEnum
        from .local_listing_distance import LocalListingDistance

        fields: dict[str, Callable[[Any], None]] = {
            "categoryId": lambda n : setattr(self, 'category_id', n.get_str_value()),
            "categoryTreeId": lambda n : setattr(self, 'category_tree_id', n.get_str_value()),
            "depositSupported": lambda n : setattr(self, 'deposit_supported', n.get_bool_value()),
            "ebayMotorsProAdFormatEnabled": lambda n : setattr(self, 'ebay_motors_pro_ad_format_enabled', n.get_enum_value(AdFormatEnabledEnum)),
            "ebayMotorsProAutoAcceptEnabled": lambda n : setattr(self, 'ebay_motors_pro_auto_accept_enabled', n.get_bool_value()),
            "ebayMotorsProAutoDeclineEnabled": lambda n : setattr(self, 'ebay_motors_pro_auto_decline_enabled', n.get_bool_value()),
            "ebayMotorsProBestOfferEnabled": lambda n : setattr(self, 'ebay_motors_pro_best_offer_enabled', n.get_enum_value(ClassifiedAdBestOfferEnabledEnum)),
            "ebayMotorsProCompanyNameEnabled": lambda n : setattr(self, 'ebay_motors_pro_company_name_enabled', n.get_bool_value()),
            "ebayMotorsProContactByAddressEnabled": lambda n : setattr(self, 'ebay_motors_pro_contact_by_address_enabled', n.get_bool_value()),
            "ebayMotorsProContactByEmailEnabled": lambda n : setattr(self, 'ebay_motors_pro_contact_by_email_enabled', n.get_bool_value()),
            "ebayMotorsProContactByPhoneEnabled": lambda n : setattr(self, 'ebay_motors_pro_contact_by_phone_enabled', n.get_bool_value()),
            "ebayMotorsProCounterOfferEnabled": lambda n : setattr(self, 'ebay_motors_pro_counter_offer_enabled', n.get_bool_value()),
            "ebayMotorsProPaymentMethodCheckOutEnabled": lambda n : setattr(self, 'ebay_motors_pro_payment_method_check_out_enabled', n.get_enum_value(ClassifiedAdPaymentMethodEnabledEnum)),
            "ebayMotorsProPhoneCount": lambda n : setattr(self, 'ebay_motors_pro_phone_count', n.get_int_value()),
            "ebayMotorsProSellerContactDetailsEnabled": lambda n : setattr(self, 'ebay_motors_pro_seller_contact_details_enabled', n.get_bool_value()),
            "ebayMotorsProShippingMethodEnabled": lambda n : setattr(self, 'ebay_motors_pro_shipping_method_enabled', n.get_bool_value()),
            "ebayMotorsProStreetCount": lambda n : setattr(self, 'ebay_motors_pro_street_count', n.get_int_value()),
            "epidSupported": lambda n : setattr(self, 'epid_supported', n.get_bool_value()),
            "kTypeSupported": lambda n : setattr(self, 'k_type_supported', n.get_bool_value()),
            "localListingDistances": lambda n : setattr(self, 'local_listing_distances', n.get_collection_of_object_values(LocalListingDistance)),
            "localMarketAdFormatEnabled": lambda n : setattr(self, 'local_market_ad_format_enabled', n.get_enum_value(AdFormatEnabledEnum)),
            "localMarketAutoAcceptEnabled": lambda n : setattr(self, 'local_market_auto_accept_enabled', n.get_bool_value()),
            "localMarketAutoDeclineEnabled": lambda n : setattr(self, 'local_market_auto_decline_enabled', n.get_bool_value()),
            "localMarketBestOfferEnabled": lambda n : setattr(self, 'local_market_best_offer_enabled', n.get_enum_value(ClassifiedAdBestOfferEnabledEnum)),
            "localMarketCompanyNameEnabled": lambda n : setattr(self, 'local_market_company_name_enabled', n.get_bool_value()),
            "localMarketContactByAddressEnabled": lambda n : setattr(self, 'local_market_contact_by_address_enabled', n.get_bool_value()),
            "localMarketContactByEmailEnabled": lambda n : setattr(self, 'local_market_contact_by_email_enabled', n.get_bool_value()),
            "localMarketContactByPhoneEnabled": lambda n : setattr(self, 'local_market_contact_by_phone_enabled', n.get_bool_value()),
            "localMarketCounterOfferEnabled": lambda n : setattr(self, 'local_market_counter_offer_enabled', n.get_bool_value()),
            "localMarketNonSubscription": lambda n : setattr(self, 'local_market_non_subscription', n.get_bool_value()),
            "localMarketPaymentMethodCheckOutEnabled": lambda n : setattr(self, 'local_market_payment_method_check_out_enabled', n.get_enum_value(ClassifiedAdPaymentMethodEnabledEnum)),
            "localMarketPhoneCount": lambda n : setattr(self, 'local_market_phone_count', n.get_int_value()),
            "localMarketPremiumSubscription": lambda n : setattr(self, 'local_market_premium_subscription', n.get_bool_value()),
            "localMarketRegularSubscription": lambda n : setattr(self, 'local_market_regular_subscription', n.get_bool_value()),
            "localMarketSellerContactDetailsEnabled": lambda n : setattr(self, 'local_market_seller_contact_details_enabled', n.get_bool_value()),
            "localMarketShippingMethodEnabled": lambda n : setattr(self, 'local_market_shipping_method_enabled', n.get_bool_value()),
            "localMarketSpecialitySubscription": lambda n : setattr(self, 'local_market_speciality_subscription', n.get_bool_value()),
            "localMarketStreetCount": lambda n : setattr(self, 'local_market_street_count', n.get_int_value()),
            "maxGranularFitmentCount": lambda n : setattr(self, 'max_granular_fitment_count', n.get_int_value()),
            "maxItemCompatibility": lambda n : setattr(self, 'max_item_compatibility', n.get_int_value()),
            "minItemCompatibility": lambda n : setattr(self, 'min_item_compatibility', n.get_int_value()),
            "nonSubscription": lambda n : setattr(self, 'non_subscription', n.get_enum_value(GeographicExposureEnum)),
            "premiumSubscription": lambda n : setattr(self, 'premium_subscription', n.get_enum_value(GeographicExposureEnum)),
            "regularSubscription": lambda n : setattr(self, 'regular_subscription', n.get_enum_value(GeographicExposureEnum)),
            "sellerProvidedTitleSupported": lambda n : setattr(self, 'seller_provided_title_supported', n.get_bool_value()),
            "specialitySubscription": lambda n : setattr(self, 'speciality_subscription', n.get_enum_value(GeographicExposureEnum)),
            "vinSupported": lambda n : setattr(self, 'vin_supported', n.get_bool_value()),
            "vrmSupported": lambda n : setattr(self, 'vrm_supported', n.get_bool_value()),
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
        writer.write_bool_value("depositSupported", self.deposit_supported)
        writer.write_enum_value("ebayMotorsProAdFormatEnabled", self.ebay_motors_pro_ad_format_enabled)
        writer.write_bool_value("ebayMotorsProAutoAcceptEnabled", self.ebay_motors_pro_auto_accept_enabled)
        writer.write_bool_value("ebayMotorsProAutoDeclineEnabled", self.ebay_motors_pro_auto_decline_enabled)
        writer.write_enum_value("ebayMotorsProBestOfferEnabled", self.ebay_motors_pro_best_offer_enabled)
        writer.write_bool_value("ebayMotorsProCompanyNameEnabled", self.ebay_motors_pro_company_name_enabled)
        writer.write_bool_value("ebayMotorsProContactByAddressEnabled", self.ebay_motors_pro_contact_by_address_enabled)
        writer.write_bool_value("ebayMotorsProContactByEmailEnabled", self.ebay_motors_pro_contact_by_email_enabled)
        writer.write_bool_value("ebayMotorsProContactByPhoneEnabled", self.ebay_motors_pro_contact_by_phone_enabled)
        writer.write_bool_value("ebayMotorsProCounterOfferEnabled", self.ebay_motors_pro_counter_offer_enabled)
        writer.write_enum_value("ebayMotorsProPaymentMethodCheckOutEnabled", self.ebay_motors_pro_payment_method_check_out_enabled)
        writer.write_int_value("ebayMotorsProPhoneCount", self.ebay_motors_pro_phone_count)
        writer.write_bool_value("ebayMotorsProSellerContactDetailsEnabled", self.ebay_motors_pro_seller_contact_details_enabled)
        writer.write_bool_value("ebayMotorsProShippingMethodEnabled", self.ebay_motors_pro_shipping_method_enabled)
        writer.write_int_value("ebayMotorsProStreetCount", self.ebay_motors_pro_street_count)
        writer.write_bool_value("epidSupported", self.epid_supported)
        writer.write_bool_value("kTypeSupported", self.k_type_supported)
        writer.write_collection_of_object_values("localListingDistances", self.local_listing_distances)
        writer.write_enum_value("localMarketAdFormatEnabled", self.local_market_ad_format_enabled)
        writer.write_bool_value("localMarketAutoAcceptEnabled", self.local_market_auto_accept_enabled)
        writer.write_bool_value("localMarketAutoDeclineEnabled", self.local_market_auto_decline_enabled)
        writer.write_enum_value("localMarketBestOfferEnabled", self.local_market_best_offer_enabled)
        writer.write_bool_value("localMarketCompanyNameEnabled", self.local_market_company_name_enabled)
        writer.write_bool_value("localMarketContactByAddressEnabled", self.local_market_contact_by_address_enabled)
        writer.write_bool_value("localMarketContactByEmailEnabled", self.local_market_contact_by_email_enabled)
        writer.write_bool_value("localMarketContactByPhoneEnabled", self.local_market_contact_by_phone_enabled)
        writer.write_bool_value("localMarketCounterOfferEnabled", self.local_market_counter_offer_enabled)
        writer.write_bool_value("localMarketNonSubscription", self.local_market_non_subscription)
        writer.write_enum_value("localMarketPaymentMethodCheckOutEnabled", self.local_market_payment_method_check_out_enabled)
        writer.write_int_value("localMarketPhoneCount", self.local_market_phone_count)
        writer.write_bool_value("localMarketPremiumSubscription", self.local_market_premium_subscription)
        writer.write_bool_value("localMarketRegularSubscription", self.local_market_regular_subscription)
        writer.write_bool_value("localMarketSellerContactDetailsEnabled", self.local_market_seller_contact_details_enabled)
        writer.write_bool_value("localMarketShippingMethodEnabled", self.local_market_shipping_method_enabled)
        writer.write_bool_value("localMarketSpecialitySubscription", self.local_market_speciality_subscription)
        writer.write_int_value("localMarketStreetCount", self.local_market_street_count)
        writer.write_int_value("maxGranularFitmentCount", self.max_granular_fitment_count)
        writer.write_int_value("maxItemCompatibility", self.max_item_compatibility)
        writer.write_int_value("minItemCompatibility", self.min_item_compatibility)
        writer.write_enum_value("nonSubscription", self.non_subscription)
        writer.write_enum_value("premiumSubscription", self.premium_subscription)
        writer.write_enum_value("regularSubscription", self.regular_subscription)
        writer.write_bool_value("sellerProvidedTitleSupported", self.seller_provided_title_supported)
        writer.write_enum_value("specialitySubscription", self.speciality_subscription)
        writer.write_bool_value("vinSupported", self.vin_supported)
        writer.write_bool_value("vrmSupported", self.vrm_supported)
        writer.write_additional_data_value(self.additional_data)
    

