"""
Copyright 2026 binary butterfly GmbH
Use of this source code is governed by an MIT-style license that can be found in the LICENSE.txt.
"""

from unittest.mock import Mock

import pytest
from requests_mock import Mocker
from syrupy.assertion import SnapshotAssertion

from parkapi_sources.converters import Autohof24WoerrstadtPullConverter
from parkapi_sources.util import RequestHelper
from tests.converters.helper import (
    get_data_path,
    validate_realtime_parking_site_inputs,
    validate_static_parking_site_inputs,
)


@pytest.fixture
def autohof_24_woerrstadt_config_helper(mocked_config_helper: Mock):
    config = {
        'PARK_API_MOBILITHEK_CERT': '/dev/null',
        'PARK_API_MOBILITHEK_KEY': '/dev/null',
        'PARK_API_MOBILITHEK_AUTOHOF_24_WOERRSTADT_STATIC_SUBSCRIPTION_ID': 1111111111,
        'PARK_API_MOBILITHEK_AUTOHOF_24_WOERRSTADT_REALTIME_SUBSCRIPTION_ID': 2222222222,
    }
    mocked_config_helper.get.side_effect = lambda key, default=None: config.get(key, default)
    return mocked_config_helper


@pytest.fixture
def autohof_24_woerrstadt_pull_converter(
    autohof_24_woerrstadt_config_helper: Mock,
    request_helper: RequestHelper,
) -> Autohof24WoerrstadtPullConverter:
    return Autohof24WoerrstadtPullConverter(
        config_helper=autohof_24_woerrstadt_config_helper, request_helper=request_helper
    )


class Autohof24WoerrstadtPullConverterTest:
    @staticmethod
    def test_get_static_parking_sites(
        autohof_24_woerrstadt_pull_converter: Autohof24WoerrstadtPullConverter,
        requests_mock: Mocker,
        snapshot: SnapshotAssertion,
    ):
        requests_mock.get(
            'https://mobilithek.info:8443/mobilithek/api/v1.0/subscription/1111111111/clientPullService'
            '?subscriptionID=1111111111',
            text=get_data_path('autohof_24_woerrstadt-static.xml').read_text(),
        )

        static_parking_site_inputs, import_parking_site_exceptions = (
            autohof_24_woerrstadt_pull_converter.get_static_parking_sites()
        )

        assert len(static_parking_site_inputs) == 1
        assert len(import_parking_site_exceptions) == 0

        validate_static_parking_site_inputs(static_parking_site_inputs, snapshot)

    @staticmethod
    def test_get_realtime_parking_sites(
        autohof_24_woerrstadt_pull_converter: Autohof24WoerrstadtPullConverter,
        requests_mock: Mocker,
        snapshot: SnapshotAssertion,
    ):
        requests_mock.get(
            'https://mobilithek.info:8443/mobilithek/api/v1.0/subscription/2222222222/clientPullService'
            '?subscriptionID=2222222222',
            text=get_data_path('autohof_24_woerrstadt-realtime.xml').read_text(),
        )

        realtime_parking_site_inputs, import_parking_site_exceptions = (
            autohof_24_woerrstadt_pull_converter.get_realtime_parking_sites()
        )

        assert len(realtime_parking_site_inputs) == 1
        assert len(import_parking_site_exceptions) == 0

        validate_realtime_parking_site_inputs(realtime_parking_site_inputs, snapshot)
