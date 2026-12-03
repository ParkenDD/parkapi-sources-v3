"""
Copyright 2026 binary butterfly GmbH
Use of this source code is governed by an MIT-style license that can be found in the LICENSE.txt.
"""

from parkapi_sources.converters.base_converter import ParkingSiteBaseConverter
from parkapi_sources.converters.base_converter.datex2 import ParkingRecordStatusMixin, UrbanParkingSiteMixin
from parkapi_sources.converters.base_converter.pull import MobilithekParkingSitePullConverter
from parkapi_sources.models import SourceInfo


class TrierPullConverter(
    UrbanParkingSiteMixin,
    ParkingRecordStatusMixin,
    MobilithekParkingSitePullConverter,
    ParkingSiteBaseConverter,
):
    """
    The data is valid against DATEX II 2.3, but one parking record has no coordinates and another one has no capacity,
    so they are not imported. See https://github.com/datex2-tools/datex2-publications-issues/issues/36
    """

    config_key = 'TRIER'

    source_info = SourceInfo(
        uid='trier',
        name='Stadtwerke Trier',
        public_url='https://mobilithek.info/offers/966395563687505920',
        attribution_contributor='SWT Anstalt des öffentlichen Rechts der Stadt Trier',
        attribution_license='Datenlizenz Deutschland – Namensnennung – Version 2.0',
        attribution_url='https://www.govdata.de/dl-de/by-2-0',
        has_realtime_data=True,
    )
