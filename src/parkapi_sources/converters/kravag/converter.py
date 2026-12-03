"""
Copyright 2026 binary butterfly GmbH
Use of this source code is governed by an MIT-style license that can be found in the LICENSE.txt.
"""

from parkapi_sources.converters.base_converter import ParkingSiteBaseConverter
from parkapi_sources.converters.base_converter.datex2 import InterUrbanParkingSiteMixin, ParkingRecordStatusMixin
from parkapi_sources.converters.base_converter.pull import MobilithekParkingSitePullConverter
from parkapi_sources.models import SourceInfo


class KravagPullConverter(
    InterUrbanParkingSiteMixin,
    ParkingRecordStatusMixin,
    MobilithekParkingSitePullConverter,
    ParkingSiteBaseConverter,
):
    """
    The static data is invalid against its ITP profile: some parkingDescription values are longer than the allowed
    1024 characters. The description is not imported, so this does not affect the import. Additionally, all timestamps
    are UTC without timezone, but timestamps without timezone are interpreted as local time, so they are imported one
    hour (two hours in summer) too early. See https://github.com/datex2-tools/datex2-publications-issues/issues/35
    """

    config_key = 'KRAVAG'

    source_info = SourceInfo(
        uid='kravag',
        name='KRAVAG Truck Parking',
        public_url='https://mobilithek.info/offers/110000000003578000',
        attribution_contributor='STARTRAIFF GmbH',
        has_realtime_data=True,
    )
