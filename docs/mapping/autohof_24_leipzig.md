# 24-TOTAL Autohof Leipzig Flughafen

24 - RE Real Estate GmbH publishes the truck parking site 24-TOTAL Autohof Leipzig Flughafen as Datex II `ParkingTablePublication` via the
[Mobilithek](https://mobilithek.info/offers/110000000003458002). The publication contains one `parkingRecord` of type
`InterUrbanParkingSite`. For each `parkingRecord` a `ParkingSite` is generated using the generic class
`InterUrbanParkingSiteMixin`. Realtime data is provided in a separate Datex II `ParkingStatusPublication` and handled by
the generic class `ParkingRecordStatusMixin`. Both publications are valid against the ITP profiles.

**Implausible data:** the publication is XSD-valid, but the address of the parking site is in Regensburg
(`Osterhofener Str. 12, 93047 Regensburg`) instead of Leipzig. The coordinates are in Leipzig. The address is imported
as published.

Static values:

* `purpose` is always `CAR`
* `type` is always `OFF_STREET_PARKING_GROUND` (derived from `interUrbanParkingSiteLocation`, which is always
  `motorway`)
* `has_realtime_data` is always `true`
* parking records with a `parkingNumberOfSpaces` of `0` are ignored

| Datex II field                | Type                                                            | Cardinality | Mapping                | Comment                                         |
|-------------------------------|-----------------------------------------------------------------|-------------|------------------------|-------------------------------------------------|
| @type                         | enum                                                            | 1           |                        | `xsi:type`, always `InterUrbanParkingSite`      |
| @id                           | string                                                          | 1           | uid                    |                                                 |
| @version                      | string                                                          | 1           |                        | always `1`                                      |
| parkingName.values.value      | string                                                          | 1           | name                   | German value (`lang="de"`)                      |
| parkingRecordVersionTime      | datetime                                                        | 1           | static_data_updated_at | set to the publication time                     |
| operator                      | [operator](#operator)                                           | 1           | operator_name          |                                                 |
| parkingLocation               | [parkingLocation](#parkingLocation)                             | 1           |                        |                                                 |
| tariffsAndPayment             | object                                                          | 1           |                        | one `chargeBand` with a charge in EUR, not used |
| groupOfParkingSpaces          | [groupOfParkingSpaces](#groupOfParkingSpaces)                   | 1           | restrictions, capacity |                                                 |
| parkingSiteAddress            | [parkingSiteAddress](#parkingSiteAddress)                       | 1           | address                |                                                 |
| parkingAccess                 | [parkingAccess](#parkingAccess)                                 | 1           |                        |                                                 |
| parkingStandardsAndSecurity   | object                                                          | 1           |                        | `parkingSecurity` always `unknown`              |
| interUrbanParkingSiteLocation | [InterUrbanParkingSiteLocation](#InterUrbanParkingSiteLocation) | 1           | type                   | always `motorway`                               |

### operator

| Datex II field                 | Type   | Cardinality | Mapping       | Comment                             |
|--------------------------------|--------|-------------|---------------|-------------------------------------|
| @type                          | enum   | 1           |               | `xsi:type`, always `ContactDetails` |
| contactOrganisationName.values | string | 1           | operator_name |                                     |

### parkingLocation

| Datex II field                                | Type    | Cardinality | Mapping | Comment                    |
|-----------------------------------------------|---------|-------------|---------|----------------------------|
| @type                                         | enum    | 1           |         | `xsi:type`, always `Point` |
| pointByCoordinates.pointCoordinates.latitude  | numeric | 1           | lat     |                            |
| pointByCoordinates.pointCoordinates.longitude | numeric | 1           | lon     |                            |

### groupOfParkingSpaces

The capacity of all groups with `assignedParkingAmongOthers` `vehicleType` `lorry` is mapped to a restriction of type
`TRUCK`. The publication has just one group, which contains all spaces.

| Datex II field                                                                   | Type    | Cardinality | Mapping               | Comment                       |
|----------------------------------------------------------------------------------|---------|-------------|-----------------------|-------------------------------|
| parkingSpaceBasics.@type                                                         | enum    | 1           |                       | always `GroupOfParkingSpaces` |
| parkingSpaceBasics.parkingSpaceOrGroupIdentifier.values                          | string  | 1           |                       | always `LKW-Plätze`           |
| parkingSpaceBasics.assignedParkingAmongOthers.vehicleCharacteristics.vehicleType | enum    | 1           | restrictions.type     | always `lorry`                |
| parkingSpaceBasics.parkingNumberOfSpaces                                         | integer | 1           | restrictions.capacity |                               |
| parkingSpaceBasics.parkingTypeOfGroup                                            | enum    | 1           |                       | always `other`                |

### parkingSiteAddress

Assembled into `address` as `<street> <house number>, <postcode> <city>`. Street and house number are swapped in the
data, so the address starts with the house number.

| Datex II field            | Type   | Cardinality | Mapping | Comment                                   |
|---------------------------|--------|-------------|---------|-------------------------------------------|
| @type                     | enum   | 1           |         | always `ContactDetails`                   |
| contactDetailsStreet      | string | 1           | address | contains the house number (`12`)          |
| contactDetailsHouseNumber | string | 1           | address | contains the street (`Osterhofener Str.`) |
| contactDetailsPostcode    | string | 1           | address | `93047`                                   |
| contactDetailsCity.values | string | 1           | address | `Regensburg`                              |

### parkingAccess

| Datex II field                               | Type   | Cardinality | Mapping | Comment                                                  |
|----------------------------------------------|--------|-------------|---------|----------------------------------------------------------|
| @id                                          | string | 1           |         |                                                          |
| accessCategory                               | enum   | 1           |         | always `vehicleEntrance`                                 |
| primaryRoad.roadIdentifier.values            | string | 1           |         | motorway, `A9`                                           |
| primaryRoad.roadDestination.values           | string | 1           |         | direction, `Nürnberg`                                    |
| location.pointByCoordinates.pointCoordinates | object | 1           |         | not in decimal degrees (factor 100000 missing), not used |


## Realtime data

Each `parkingRecordStatus` references a `parkingRecord` by id.

| Datex II field                               | Type                                                  | Cardinality | Mapping                  | Comment                                |
|----------------------------------------------|-------------------------------------------------------|-------------|--------------------------|----------------------------------------|
| @type                                        | enum                                                  | 1           |                          | `xsi:type`, always `ParkingSiteStatus` |
| parkingRecordReference.@id                   | string                                                | 1           | uid                      |                                        |
| parkingStatusOriginTime                      | datetime                                              | ?           | realtime_data_updated_at | defaults to import time if absent      |
| parkingOccupancy.parkingNumberOfVacantSpaces | integer                                               | 1           | realtime_free_capacity   |                                        |
| parkingSiteStatus                            | enum                                                  | 1           |                          | always `unknown`, not used             |
| parkingSiteOpeningStatus                     | [ParkingSiteOpeningStatus](#ParkingSiteOpeningStatus) | 1           | realtime_opening_status  | always `statusUnknown`                 |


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
