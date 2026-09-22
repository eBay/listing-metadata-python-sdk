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
    from .image import Image
    from .location import Location

@dataclass
class CharityOrg(AdditionalDataHolder, Parsable):
    """
    The full location, ID, logo and other details of the charity organization.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The ID of the charitable organization.
    charity_org_id: Optional[str] = None
    # The description of the charitable organization.
    description: Optional[str] = None
    # The location details of the charitable organization.
    location: Optional[Location] = None
    # The logo of the charitable organization.
    logo_image: Optional[Image] = None
    # The mission statement of the charitable organization.
    mission_statement: Optional[str] = None
    # The name of the charitable organization.
    name: Optional[str] = None
    # The registration ID for the charitable organization.<br /><br /><span class="tablenote"><span style="color:#004680"><strong>Note:</strong></span> For the US marketplace, this is the EIN.</span>
    registration_id: Optional[str] = None
    # The link to the website for the charitable organization.
    website: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CharityOrg:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CharityOrg
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CharityOrg()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .image import Image
        from .location import Location

        from .image import Image
        from .location import Location

        fields: dict[str, Callable[[Any], None]] = {
            "charityOrgId": lambda n : setattr(self, 'charity_org_id', n.get_str_value()),
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "location": lambda n : setattr(self, 'location', n.get_object_value(Location)),
            "logoImage": lambda n : setattr(self, 'logo_image', n.get_object_value(Image)),
            "missionStatement": lambda n : setattr(self, 'mission_statement', n.get_str_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "registrationId": lambda n : setattr(self, 'registration_id', n.get_str_value()),
            "website": lambda n : setattr(self, 'website', n.get_str_value()),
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
        writer.write_str_value("charityOrgId", self.charity_org_id)
        writer.write_str_value("description", self.description)
        writer.write_object_value("location", self.location)
        writer.write_object_value("logoImage", self.logo_image)
        writer.write_str_value("missionStatement", self.mission_statement)
        writer.write_str_value("name", self.name)
        writer.write_str_value("registrationId", self.registration_id)
        writer.write_str_value("website", self.website)
        writer.write_additional_data_value(self.additional_data)
    

