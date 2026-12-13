"""
Copyright 2026 binary butterfly GmbH
Use of this source code is governed by an MIT-style license that can be found in the LICENSE.txt.
"""

from unittest.mock import Mock

import pytest
from requests_mock import Mocker
from syrupy.assertion import SnapshotAssertion

from parkapi_sources.converters import TrierPullConverter
from parkapi_sources.util import RequestHelper
from tests.converters.helper import (
    get_data_path,
    validate_realtime_parking_site_inputs,
    validate_static_parking_site_inputs,
)


@pytest.fixture
def trier_config_helper(mocked_config_helper: Mock):
    config = {
        'PARK_API_MOBILITHEK_CERT': '/dev/null',
        'PARK_API_MOBILITHEK_KEY': '/dev/null',
        'PARK_API_MOBILITHEK_TRIER_STATIC_SUBSCRIPTION_ID': 1111111111,
        'PARK_API_MOBILITHEK_TRIER_REALTIME_SUBSCRIPTION_ID': 2222222222,
    }
    mocked_config_helper.get.side_effect = lambda key, default=None: config.get(key, default)
    return mocked_config_helper


@pytest.fixture
def trier_pull_converter(
    trier_config_helper: Mock,
    request_helper: RequestHelper,
) -> TrierPullConverter:
    return TrierPullConverter(config_helper=trier_config_helper, request_helper=request_helper)


class TrierPullConverterTest:
    @staticmethod
    def test_get_static_parking_sites(
        trier_pull_converter: TrierPullConverter,
        requests_mock: Mocker,
        snapshot: SnapshotAssertion,
    ):
        requests_mock.get(
            'https://mobilithek.info:8443/mobilithek/api/v1.0/subscription/1111111111/clientPullService'
            '?subscriptionID=1111111111',
            text=get_data_path('trier-static.xml').read_text(),
        )

        static_parking_site_inputs, import_parking_site_exceptions = trier_pull_converter.get_static_parking_sites()

        assert len(static_parking_site_inputs) == 27
        # One parking record has an empty parkingLocation, another one has no parkingNumberOfSpaces
        assert len(import_parking_site_exceptions) == 2

        validate_static_parking_site_inputs(static_parking_site_inputs, snapshot)

    @staticmethod
    def test_get_realtime_parking_sites(
        trier_pull_converter: TrierPullConverter,
        requests_mock: Mocker,
        snapshot: SnapshotAssertion,
    ):
        requests_mock.get(
            'https://mobilithek.info:8443/mobilithek/api/v1.0/subscription/2222222222/clientPullService'
            '?subscriptionID=2222222222',
            text=get_data_path('trier-realtime.xml').read_text(),
        )

        realtime_parking_site_inputs, import_parking_site_exceptions = trier_pull_converter.get_realtime_parking_sites()

        assert len(realtime_parking_site_inputs) == 29
        assert len(import_parking_site_exceptions) == 0

        validate_realtime_parking_site_inputs(realtime_parking_site_inputs, snapshot)
