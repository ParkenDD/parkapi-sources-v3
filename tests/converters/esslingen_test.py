"""
Copyright 2024 binary butterfly GmbH
Use of this source code is governed by an MIT-style license that can be found in the LICENSE.txt.
"""

import json
from datetime import datetime, timezone
from unittest.mock import Mock

import pytest
from syrupy.assertion import SnapshotAssertion

from parkapi_sources.converters import EsslingenPushConverter
from parkapi_sources.util import RequestHelper
from tests.converters.helper import get_data_path, validate_static_parking_site_inputs


@pytest.fixture
def esslingen_push_converter(mocked_config_helper: Mock, request_helper: RequestHelper) -> EsslingenPushConverter:
    return EsslingenPushConverter(config_helper=mocked_config_helper, request_helper=request_helper)


class EsslingenPushConverterTest:
    @staticmethod
    def test_get_static_parking_sites(esslingen_push_converter: EsslingenPushConverter, snapshot: SnapshotAssertion):
        with get_data_path('esslingen.geojson').open() as esslingen_file:
            esslingen_data = json.loads(esslingen_file.read())

        static_parking_site_inputs, import_parking_site_exceptions = esslingen_push_converter.handle_json(
            esslingen_data,
        )

        assert len(static_parking_site_inputs) == 7285
        assert len(import_parking_site_exceptions) == 15

        validate_static_parking_site_inputs(static_parking_site_inputs, snapshot)

    @staticmethod
    @pytest.mark.parametrize('include_review_date', [False, True], ids=['missing', 'null'])
    def test_missing_static_data_updated_at_uses_import_time(
        esslingen_push_converter: EsslingenPushConverter,
        include_review_date: bool,
    ):
        before_import = datetime.now(timezone.utc)
        properties: dict[str, str | int | None] = {
            'fid': 1,
            'Anzahl der Stellplätze': 1,
            'Parkplatz Typ': 'Parkplatz für die Öffentlichkeit ohne Beschränkungen',
        }
        if include_review_date:
            properties['ueberpruefungsdatum'] = None

        static_parking_site_inputs, import_parking_site_exceptions = esslingen_push_converter.handle_json(
            {
                'type': 'FeatureCollection',
                'features': [
                    {
                        'type': 'Feature',
                        'properties': properties,
                        'geometry': {
                            'type': 'Polygon',
                            'coordinates': [
                                [
                                    [522499, 5398863],
                                    [522500, 5398863],
                                    [522500, 5398864],
                                    [522499, 5398864],
                                    [522499, 5398863],
                                ],
                            ],
                        },
                    },
                ],
            },
        )
        after_import = datetime.now(timezone.utc)

        assert import_parking_site_exceptions == []
        assert len(static_parking_site_inputs) == 1
        assert before_import <= static_parking_site_inputs[0].static_data_updated_at <= after_import
