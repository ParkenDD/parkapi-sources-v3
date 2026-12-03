# STARTRAIFF: KRAVAG Truck Parking

STARTRAIFF GmbH publishes the truck parking sites of KRAVAG Truck Parking as Datex II `ParkingTablePublication` via the
[Mobilithek](https://mobilithek.info/offers/110000000003578000). A parking site is represented by a `parkingRecord` of
type `InterUrbanParkingSite`. For each `parkingRecord` a `ParkingSite` is generated using the generic class
`InterUrbanParkingSiteMixin`. Realtime data is provided in a separate Datex II `ParkingStatusPublication` via the
[Mobilithek](https://mobilithek.info/offers/110000000003578001) and handled by the generic class
`ParkingRecordStatusMixin`.

**Invalid DATEX II:** the static publication does not validate against its ITP profile, because some
`parkingDescription` values are longer than the allowed 1024 characters. `parkingDescription` is not imported, so this
does not affect the import. The realtime publication is valid against its ITP profile.

**Implausible data:** all timestamps have no timezone, which is valid DATEX II, but ambiguous. They are UTC, but
timestamps without timezone are interpreted as local time (`Europe/Berlin`), so they are imported one hour (two hours in
summer) too early.

Issues are tracked at https://github.com/datex2-tools/datex2-publications-issues/issues/35

Static values:

* `purpose` is always `CAR`
* `type` is always `OFF_STREET_PARKING_GROUND`, because `interUrbanParkingSiteLocation` is always `other`
* `has_realtime_data` is always `true`
* `restrictions` is always one restriction of type `TRUCK` with the full capacity, because `parkingUsageScenario` is
  always `truckParking` and there is no `groupOfParkingSpaces`
* parking records with a `parkingNumberOfSpaces` of `0` are ignored

| Datex II field                | Type                                                            | Cardinality | Mapping                | Comment                                         |
|-------------------------------|-----------------------------------------------------------------|-------------|------------------------|-------------------------------------------------|
| @type                         | enum                                                            | 1           |                        | `xsi:type`, always `InterUrbanParkingSite`      |
| @id                           | string                                                          | 1           | uid                    |                                                 |
| @version                      | string                                                          | 1           |                        |                                                 |
| parkingName.values.value      | string                                                          | 1           | name                   | German value (`lang="de"`)                      |
| parkingDescription.values     | string                                                          | 1           |                        | Markdown, German and English, not used          |
| parkingRecordVersionTime      | datetime                                                        | 1           | static_data_updated_at | UTC without timezone, read as local time       |
| parkingNumberOfSpaces         | integer                                                         | 1           | capacity               |                                                 |
| operator                      | object                                                          | 1           |                        | phone number and e-mail address only, not used  |
| parkingLocation               | [parkingLocation](#parkingLocation)                             | 1           |                        |                                                 |
| parkingSiteAddress            | [parkingSiteAddress](#parkingSiteAddress)                       | 1           | address                |                                                 |
| parkingUsageScenario          | [parkingUsageScenario](#parkingUsageScenario)                   | 1           | restrictions           |                                                 |
| parkingAccess                 | object                                                          | 1           |                        | address and coordinates of the entrance, unused |
| parkingStandardsAndSecurity   | object                                                          | 1           |                        | not used                                        |
| interUrbanParkingSiteLocation | [InterUrbanParkingSiteLocation](#InterUrbanParkingSiteLocation) | 1           | type                   | always `other`                                  |

### parkingLocation

| Datex II field                                | Type    | Cardinality | Mapping | Comment                    |
|-----------------------------------------------|---------|-------------|---------|----------------------------|
| @type                                         | enum    | 1           |         | `xsi:type`, always `Point` |
| pointByCoordinates.pointCoordinates.latitude  | numeric | 1           | lat     |                            |
| pointByCoordinates.pointCoordinates.longitude | numeric | 1           | lon     |                            |

### parkingSiteAddress

Assembled into `address` as `<street> <house number>, <postcode> <city>`.

| Datex II field            | Type   | Cardinality | Mapping | Comment                 |
|---------------------------|--------|-------------|---------|-------------------------|
| @type                     | enum   | 1           |         | always `ContactDetails` |
| contactDetailsStreet      | string | 1           | address |                         |
| contactDetailsHouseNumber | string | 1           | address |                         |
| contactDetailsPostcode    | string | 1           | address |                         |
| contactDetailsCity.values | string | 1           | address |                         |
| country                   | string | 1           |         | always `de`             |

### parkingUsageScenario

If any scenario is `truckParking` and there is no `groupOfParkingSpaces` for lorries, a restriction of type `TRUCK` with
the capacity of the parking site is created.

| Datex II field                            | Type    | Cardinality | Mapping           | Comment               |
|-------------------------------------------|---------|-------------|-------------------|-----------------------|
| @scenarioIndex                            | integer | 1           |                   |                       |
| parkingUsageScenario.parkingUsageScenario | enum    | 1           | restrictions.type | always `truckParking` |


## Realtime data

Each `parkingRecordStatus` references a `parkingRecord` by id.

| Datex II field                               | Type                                                  | Cardinality | Mapping                  | Comment                                |
|----------------------------------------------|-------------------------------------------------------|-------------|--------------------------|----------------------------------------|
| @type                                        | enum                                                  | 1           |                          | `xsi:type`, always `ParkingSiteStatus` |
| parkingRecordReference.@id                   | string                                                | 1           | uid                      |                                        |
| parkingStatusOriginTime                      | datetime                                              | 1           | realtime_data_updated_at | UTC without timezone, read as local    |
| parkingOccupancy.parkingNumberOfVacantSpaces | integer                                               | 1           | realtime_free_capacity   |                                        |
| parkingOccupancy.parkingNumberOfVehicles     | integer                                               | 1           |                          | not used                               |
| parkingSiteStatus                            | enum                                                  | 1           |                          | not used                               |
| parkingSiteOpeningStatus                     | [ParkingSiteOpeningStatus](#ParkingSiteOpeningStatus) | 1           | realtime_opening_status  |                                        |


## Enumerations

### InterUrbanParkingSiteLocation

Mapped to `type`. Any other or missing value falls back to `OFF_STREET_PARKING_GROUND`.

| Key            | Mapping                   |
|----------------|---------------------------|
| motorway       | OFF_STREET_PARKING_GROUND |
| nearbyMotorway | OFF_STREET_PARKING_GROUND |
| layBy          | OFF_STREET_PARKING_GROUND |
| onStreet       | ON_STREET                 |
| other          | OFF_STREET_PARKING_GROUND |

### ParkingSiteOpeningStatus

Mapped to `realtime_opening_status`. Any other value leaves `realtime_opening_status` empty.

| Key            | Mapping |
|----------------|---------|
| open           | OPEN    |
| closed         | CLOSED  |
| closedAbnormal | CLOSED  |
| statusUnknown  | UNKNOWN |
