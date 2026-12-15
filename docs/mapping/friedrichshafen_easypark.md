# Friedrichshafen EasyPark
Friedrichshafen provides a static CSV file of Onstreet Parking sites inventory. Therefore, this will be a push converter.

Static values:

* `name` is always `Straßenparkplatz`
* `type` is always `ON_STREET` which is a `ParkingSiteType`
* `linear_parking_position` is always `PARKING_CENTER_LINE`
* `purpose` is always `CAR`
* `has_realtime_data` is always `false`
* Sites having the field `park_angle` with value `no_parking` should not be integrated.
* Sites having a `permissions_translation` which is no car parking at all (`Fahrradparkplatz`,
  `Fahrradparkplatz/E-Scooter`, `Feuerwehrzufahrt`) should not be integrated.
* `has_fee` is `true` if `permission_period` contains `Gebührenpflichtig`, or if
  [PermissionsTranslation](#PermissionsTranslation) maps it to `true`. Otherwise it's `false`.


| Field                   | Type                                              | Cardinality | Mapping                                             | Comment                                                                                      |
|-------------------------|---------------------------------------------------|-------------|-----------------------------------------------------|----------------------------------------------------------------------------------------------|
| id                      | integer                                           | 1           | uid                                                 |                                                                                              |
| length                  | integer                                           | 1           | capacity                                            | [ParkAngleCapacity](#ParkAngleCapacity) uses `length` for the calculation of `capacity`.     |
| park_angle              | [ParkingSiteOrientation](#ParkingSiteOrientation) | 1           | orientation/capacity                                | [ParkAngleCapacity](#ParkAngleCapacity) uses `park_angle` for the calculation of `capacity`. |
| street_side             | [ParkingSiteSide](#ParkingSiteSide)               | 1           | side                                                |                                                                                              |
| location_on_sidewalk    | numeric                                           | 1           | lat/lon/geojson                                     | The center of the LineString coordinates is used as latitude and longitude                   |
| permissions_translation | [PermissionsTranslation](#PermissionsTranslation) | 1           | restrictions, has_fee, description/fee_description  | Surrounding whitespace is stripped before the value is mapped.                               |
| permission_period       | string                                            | ?           | fee_description                                     | If available, add to  `fee_description`                                                      |
| time_limited            | string                                            | ?           | fee_description                                     | If available, add to  `fee_description`                                                      |

`fee_description` is built by joining `permissions_translation`, `permission_period` and `time_limited` with `; `,
skipping the fields which are not set.


### ParkingSiteOrientation

| Key           | Mapping       |
|---------------|---------------|
| parallel      | PARALLEL      |
| perpendicular | PERPENDICULAR |
| diagonal      | DIAGONAL      |


### ParkAngleCapacity

Since the capacity information is not provided, the field `length` (in metres) is used to calculate `capacity`.
The result of the capacity should be rounded down to whole numbers e.g. if `length/5 = 1.9` then `capacity: 1`.
As ParkingSites with a capacity of zero, do not make sense, they are set to 1, even if the calculation would result in 0.

| Key           | Mapping      | Comment                                                                                                                                         |
|---------------|--------------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| parallel      | capacity     | Calculate `capacity` with `length / 5`, where 5 (in metres) is estimated vehicle length when parked parallel to the street side                 |
| perpendicular | capacity     | Calculate `capacity` with field `length / 2.5` , where 2.5 (in metres) is estimated vehicle length when parked perpendicular to the street side |
| diagonal      | capacity     | Calculate `capacity` with field `length / 3` , where 3 (in metres) is estimated vehicle length when parked diagonally on the street side        |


### ParkingSiteSide

| Key     | Mapping |
|---------|---------|
| right   | RIGHT   |
| left    | LEFT    |


### PermissionsTranslation

Values which are not listed below are handled as validation error, so that new values in the source data get noticed.

| Key                                       | restrictions[0].type | has_fee | Comment                          |
|-------------------------------------------|----------------------|---------|----------------------------------|
| Gebührenpflichtiges Parken/Bewohnerparken | `RESIDENT`           | `true`  |                                  |
| Gebührenpflichtiges Parken                |                      | `true`  |                                  |
| Gebührenfreies Parken                     |                      | `false` |                                  |
| Parken mit Parkscheibe/Bewohnerparken     | `RESIDENT`           | `false` |                                  |
| Parken mit Parkscheibe                    |                      | `false` |                                  |
| Bewohnerparken                            | `RESIDENT`           | `false` |                                  |
| Behindertenparkplätze                     | `DISABLED`           | `false` |                                  |
| Carsharing                                | `CARSHARING`         | `false` |                                  |
| E-Parkplatz                               | `CHARGING`           | `false` |                                  |
| Ladezone                                  | `DELIVERY`           | `false` |                                  |
| Busparkplatz                              | `BUS`                | `false` |                                  |
| Fahrradparkplatz                          |                      |         | Not integrated: no car parking   |
| Fahrradparkplatz/E-Scooter                |                      |         | Not integrated: no car parking   |
| Feuerwehrzufahrt                          |                      |         | Not integrated: no car parking   |
