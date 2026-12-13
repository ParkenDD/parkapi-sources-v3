"""
Copyright 2026 binary butterfly GmbH
Use of this source code is governed by an MIT-style license that can be found in the LICENSE.txt.
"""

from parkapi_sources.converters.base_converter import ParkingSiteBaseConverter
from parkapi_sources.converters.base_converter.datex2 import InterUrbanParkingSiteMixin, ParkingRecordStatusMixin
from parkapi_sources.converters.base_converter.pull import MobilithekParkingSitePullConverter
from parkapi_sources.models import SourceInfo


class ZippelPullConverter(
    InterUrbanParkingSiteMixin,
    ParkingRecordStatusMixin,
    MobilithekParkingSitePullConverter,
    ParkingSiteBaseConverter,
):
    """
    The data is valid against its ITP profile, but partly implausible: the address is in Hamburg instead of Dummerstorf
    and has street and house number swapped, the access coordinates are not in decimal degrees, and the realtime status
    is always unknown. See https://github.com/datex2-tools/datex2-publications-issues/issues/8
    """

    config_key = 'ZIPPEL'

    source_info = SourceInfo(
        uid='zippel',
        name='Zippel Logistik: LKW-Parkplatz Dummerstorf',
        public_url='https://mobilithek.info/offers/1047107739624091648',
        attribution_contributor='Zippel Logistik GmbH',
        has_realtime_data=True,
    )
