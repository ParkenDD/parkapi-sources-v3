"""
Copyright 2026 binary butterfly GmbH
Use of this source code is governed by an MIT-style license that can be found in the LICENSE.txt.
"""

from parkapi_sources.converters.base_converter import ParkingSiteBaseConverter
from parkapi_sources.converters.base_converter.datex2 import InterUrbanParkingSiteMixin, ParkingRecordStatusMixin
from parkapi_sources.converters.base_converter.pull import MobilithekParkingSitePullConverter
from parkapi_sources.models import SourceInfo


class Autohof24WoerrstadtPullConverter(
    InterUrbanParkingSiteMixin,
    ParkingRecordStatusMixin,
    MobilithekParkingSitePullConverter,
    ParkingSiteBaseConverter,
):
    """
    The data is valid against its ITP profile, but street and house number are swapped and the access coordinates are
    not in decimal degrees. See https://github.com/datex2-tools/datex2-publications-issues/issues/23
    """

    config_key = 'AUTOHOF_24_WOERRSTADT'

    source_info = SourceInfo(
        uid='autohof_24_woerrstadt',
        name='24-TOTAL Autohof Wörrstadt',
        public_url='https://mobilithek.info/offers/110000000003466000',
        attribution_contributor='24 - RE Real Estate GmbH',
        has_realtime_data=True,
    )


class Autohof24LeipzigPullConverter(
    InterUrbanParkingSiteMixin,
    ParkingRecordStatusMixin,
    MobilithekParkingSitePullConverter,
    ParkingSiteBaseConverter,
):
    """
    The data is valid against its ITP profile, but the address of the parking site is in Regensburg instead of
    Leipzig. Additionally, street and house number are swapped and the access coordinates are not in decimal degrees.
    See https://github.com/datex2-tools/datex2-publications-issues/issues/23
    """

    config_key = 'AUTOHOF_24_LEIPZIG'

    source_info = SourceInfo(
        uid='autohof_24_leipzig',
        name='24-TOTAL Autohof Leipzig Flughafen',
        public_url='https://mobilithek.info/offers/110000000003458002',
        attribution_contributor='24 - RE Real Estate GmbH',
        has_realtime_data=True,
    )
