# Stadtwerke Trier

SWT Anstalt des öffentlichen Rechts der Stadt Trier publishes its car parks as Datex II `ParkingTablePublication` via
the [Mobilithek](https://mobilithek.info/offers/966395563687505920). A parking site is represented by a `parkingRecord`
of type `UrbanParkingSite`. For each `parkingRecord` a `ParkingSite` is generated using the generic class
`UrbanParkingSiteMixin`. Realtime data is provided in a separate Datex II `ParkingStatusPublication` via the
[Mobilithek](https://mobilithek.info/offers/973909405749452800) and handled by the generic class
`ParkingRecordStatusMixin`. Both publications are valid against DATEX II 2.3.

**Missing data:** two of 29 parking records cannot be imported, although they are XSD-valid: `PF_SB3208.3207.049247`
(`DE - Trier - Kaufhof - Obergeschoss`) has an empty `parkingLocation` without coordinates, and `PH_09`
(`Porta Nigra`) has no `parkingNumberOfSpaces`. Both are reported as import errors. Issues are tracked at
https://github.com/datex2-tools/datex2-publications-issues/issues/36

Static values:

* `purpose` is always `CAR`
* `has_realtime_data` is always `true`
* `type` is always `CAR_PARK`, because `parkingLayout` is always `multiStorey`

| Datex II field           | Type                                | Cardinality | Mapping                | Comment                                                    |
|--------------------------|-------------------------------------|-------------|------------------------|------------------------------------------------------------|
| @type                    | enum                                | 1           |                        | `xsi:type`, always `UrbanParkingSite`                      |
| @id                      | string                              | 1           | uid                    | e.g. `PF_SB8471.8371.099025` or `P_01`                     |
| @version                 | string                              | 1           |                        |                                                            |
| parkingName.values.value | string                              | 1           | name                   | sometimes an address, e.g. `Zuckerbergstraße 31, 54290...` |
| parkingRecordVersionTime | datetime                            | 1           | static_data_updated_at | set to the publication time                                |
| parkingNumberOfSpaces    | integer                             | ?           | capacity               | missing at one record, which is not imported then          |
| parkingLocation          | [parkingLocation](#parkingLocation) | 1           |                        |                                                            |
| parkingLayout            | enum                                | 1           | type                   | always `multiStorey`                                       |
| openingTimes             | object                              | 1           |                        | daily time periods, not used                               |
| urbanParkingSiteType     | enum                                | 1           |                        | always `offStreetParking`                                  |

### parkingLocation

| Datex II field                                | Type    | Cardinality | Mapping | Comment                                  |
|-----------------------------------------------|---------|-------------|---------|------------------------------------------|
| @type                                         | enum    | 1           |         | `xsi:type`, always `Point`               |
| pointByCoordinates.pointCoordinates.latitude  | numeric | ?           | lat     | missing at one record, not imported then |
| pointByCoordinates.pointCoordinates.longitude | numeric | ?           | lon     | missing at one record, not imported then |


## Realtime data

Each `parkingRecordStatus` references a `parkingRecord` by id. The publication contains status for all 29 records,
including the two which cannot be imported.

| Datex II field                                 | Type                                                  | Cardinality | Mapping                  | Comment                                |
|------------------------------------------------|-------------------------------------------------------|-------------|--------------------------|----------------------------------------|
| @type                                          | enum                                                  | 1           |                          | `xsi:type`, always `ParkingSiteStatus` |
| parkingRecordReference.@id                     | string                                                | 1           | uid                      |                                        |
| parkingStatusOriginTime                        | datetime                                              | 1           | realtime_data_updated_at |                                        |
| parkingOccupancy.parkingNumberOfSpacesOverride | integer                                               | 1           | realtime_capacity        |                                        |
| parkingOccupancy.parkingNumberOfVacantSpaces   | integer                                               | 1           | realtime_free_capacity   |                                        |
| parkingOccupancy.parkingNumberOfOccupiedSpaces | integer                                               | 1           |                          | not used                               |
| parkingOccupancy.parkingNumberOfVehicles       | integer                                               | 1           |                          | not used                               |
| parkingOccupancy.parkingOccupancy              | numeric                                               | ?           |                          | percentage, not used                   |
| parkingOccupancy.parkingOccupancyTrend         | enum                                                  | ?           |                          | not used                               |
| parkingOccupancy.vehicleCountAndRate           | object                                                | 1           |                          | incoming and outgoing vehicles, unused |
| overrideParkingThresholds                      | object                                                | ?           |                          | not used                               |
| parkingSiteStatus                              | enum                                                  | 1           |                          | not used                               |
| parkingSiteOpeningStatus                       | [ParkingSiteOpeningStatus](#ParkingSiteOpeningStatus) | 1           | realtime_opening_status  |                                        |


## Enumerations

### ParkingSiteOpeningStatus

Mapped to `realtime_opening_status`. Any other value leaves `realtime_opening_status` empty.

| Key            | Mapping |
|----------------|---------|
| open           | OPEN    |
| closed         | CLOSED  |
| closedAbnormal | CLOSED  |
| statusUnknown  | UNKNOWN |
