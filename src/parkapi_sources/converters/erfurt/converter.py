"""
Copyright 2026 binary butterfly GmbH
Use of this source code is governed by an MIT-style license that can be found in the LICENSE.txt.
"""

from parkapi_sources.converters.base_converter import ParkingSiteBaseConverter
from parkapi_sources.converters.base_converter.datex2 import ParkingFacilityMixin, ParkingFacilityStatusMixin
from parkapi_sources.converters.base_converter.pull import MobilithekParkingSitePullConverter
from parkapi_sources.models import SourceInfo


class ErfurtPullConverter(
    ParkingFacilityMixin,
    ParkingFacilityStatusMixin,
    MobilithekParkingSitePullConverter,
    ParkingSiteBaseConverter,
):
    """
    The data is not valid DATEX II according to the MDM ParkingFacility profile: both documents lack the required
    exchange and genericPublicationName elements, the parking facilities lack the required version attribute and the
    references lack the required targetClass attribute. Additionally, parkingFacilityTableName, openAllYear,
    parkingFacilityExitRate and parkingFacilityFillRate are not part of the MDM profile. See
    https://github.com/datex2-tools/datex2-publications-issues/issues/2
    """

    config_key = 'ERFURT'

    source_info = SourceInfo(
        uid='erfurt',
        name='Stadt Erfurt',
        public_url='https://mobilithek.info/offers/110000000002746001',
        attribution_contributor='Stadt Erfurt, TVA',
        has_realtime_data=True,
    )
