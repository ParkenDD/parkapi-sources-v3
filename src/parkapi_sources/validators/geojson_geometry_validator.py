"""
Copyright 2025 binary butterfly GmbH
Use of this source code is governed by an MIT-style license that can be found in the LICENSE.txt.
"""

import json
from typing import Any

import numpy as np
import pyproj
from shapely import GeometryType, GEOSException, from_geojson, get_type_id, transform
from shapely.geometry.base import BaseGeometry
from validataclass.exceptions import ValidationError
from validataclass.validators import Validator


class InvalidGeoJSONGeometryError(ValidationError):
    code = 'invalid_geojson_geometry'


class GeoJSONGeometryValidator(Validator):
    allowed_geometry_types: list[GeometryType] | None
    projection: pyproj.Proj | None

    def __init__(
        self,
        allowed_geometry_types: list[GeometryType] | None = None,
        projection: pyproj.Proj | None = None,
        **kwargs,
    ):
        super().__init__(**kwargs)
        self.allowed_geometry_types = allowed_geometry_types
        self.projection = projection

    def validate(self, input_data: Any, **kwargs: Any) -> BaseGeometry:
        try:
            geometry = from_geojson(json.dumps(input_data))
        except GEOSException as e:
            raise InvalidGeoJSONGeometryError(reason='Invalid GeoJSON geometry') from e

        if geometry.is_empty:
            raise InvalidGeoJSONGeometryError(reason='Empty GeoJSON geometry')

        if self.allowed_geometry_types and GeometryType(get_type_id(geometry)) not in self.allowed_geometry_types:
            raise InvalidGeoJSONGeometryError(reason='Invalid geometry type')

        if self.projection is not None:
            geometry = transform(geometry, self._project_coordinates, interleaved=False)

        return geometry

    def _project_coordinates(self, *args: np.ndarray) -> tuple[np.ndarray, ...]:
        """
        Projects coordinates and rounds them to 7 decimal places (~1 cm), because the last digits of projected floats
        differ between platforms (e.g. different libm versions), which would make outputs non-deterministic.
        """
        return tuple(np.round(value, 7) for value in self.projection(*args, inverse=True))
