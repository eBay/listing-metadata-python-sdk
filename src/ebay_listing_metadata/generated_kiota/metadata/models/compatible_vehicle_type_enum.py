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

from enum import Enum

class CompatibleVehicleTypeEnum(str, Enum):
    US_CARS_AND_TRUCKS = "US_CARS_AND_TRUCKS",
    US_MOTORCYCLES = "US_MOTORCYCLES",
    DE_CARS_AND_TRUCKS = "DE_CARS_AND_TRUCKS",
    UK_CARS_AND_TRUCKS = "UK_CARS_AND_TRUCKS",
    US_ATV = "US_ATV",
    AU_CARS_AND_TRUCKS = "AU_CARS_AND_TRUCKS",
    US_BOATS = "US_BOATS",
    US_ATV_UTV = "US_ATV_UTV",
    US_SNOWMOBILES = "US_SNOWMOBILES",
    US_POWERSPORTS = "US_POWERSPORTS",
    US_SCOOTERS = "US_SCOOTERS",
    US_GOLF_CARTS = "US_GOLF_CARTS",
    US_WATERCRAFTS = "US_WATERCRAFTS",
    DE_MOTORCYCLES = "DE_MOTORCYCLES",
    DE_SCOOTERS = "DE_SCOOTERS",
    UK_MOTORCYCLES = "UK_MOTORCYCLES",
    UK_SCOOTERS = "UK_SCOOTERS",
    IT_CARS_AND_TRUCKS = "IT_CARS_AND_TRUCKS",
    FR_CARS_AND_TRUCKS = "FR_CARS_AND_TRUCKS",
    ES_CARS_AND_TRUCKS = "ES_CARS_AND_TRUCKS",
    CA_CARS_AND_TRUCKS = "CA_CARS_AND_TRUCKS",
    DEFAULT_VALUE = "DEFAULT_VALUE",

