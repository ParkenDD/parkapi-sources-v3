"""
Copyright 2026 binary butterfly GmbH
Use of this source code is governed by an MIT-style license that can be found in the LICENSE.txt.
"""

from parkapi_sources.converters.base_converter import ParkingSiteBaseConverter
from parkapi_sources.converters.base_converter.datex2_v3 import ParkingRecordStatusV3Mixin, UrbanParkingSiteV3Mixin
from parkapi_sources.converters.base_converter.pull import MobilithekParkingSitePullConverter
from parkapi_sources.models import SourceInfo, StaticParkingSiteInput
from parkapi_sources.models.enums import ParkAndRideType


class VmzNiedersachsenPullConverter(
    UrbanParkingSiteV3Mixin,
    ParkingRecordStatusV3Mixin,
    MobilithekParkingSitePullConverter,
    ParkingSiteBaseConverter,
):
    """
    The data is valid against its profile Parkraummanagement DATEX II v3, but the timestamps are implausible: they are
    local time, but marked as UTC with a Z suffix, so they are one hour (two hours in summer) in the future. See
    https://github.com/datex2-tools/datex2-publications-issues/issues/24
    """

    config_key = 'VMZ_NIEDERSACHSEN'
    mobilithek_datex2_version = 3

    source_info = SourceInfo(
        uid='vmz_niedersachsen',
        name='Verkehrsmanagementzentrale Niedersachsen: Park and Ride',
        public_url='https://mobilithek.info/offers/829334258125099008',
        attribution_contributor='Verkehrsmanagementzentrale Niedersachsen',
        has_realtime_data=True,
    )

    def modify_static_parking_site_input(self, static_parking_site_input: StaticParkingSiteInput) -> None:
        # The publication just contains park and ride sites, but does not set parkingUsageScenario
        static_parking_site_input.park_and_ride_type = [ParkAndRideType.YES]
