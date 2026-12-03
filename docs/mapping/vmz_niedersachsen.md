# Verkehrsmanagementzentrale Niedersachsen: Park and Ride

The Verkehrsmanagementzentrale Niedersachsen publishes the park and ride sites of the Hannover region as Datex II v3
`ParkingTablePublication` via the [Mobilithek](https://mobilithek.info/offers/829334258125099008). A parking site is
represented by a `parkingRecord` of type `UrbanParkingSite`. For each `parkingRecord` a `ParkingSite` is generated using
the generic class `UrbanParkingSiteV3Mixin`. Realtime data is provided in a separate Datex II v3
`ParkingStatusPublication` via the [Mobilithek](https://mobilithek.info/offers/832260520632291328) and handled by the
generic class `ParkingRecordStatusV3Mixin`. Both publications are valid against the profile Parkraummanagement DATEX II
v3 01-00-00.

**Implausible data:** all timestamps (`publicationTime`, `parkingRecordVersionTime`, `parkingStatusOriginTime`) are local
time, but marked as UTC with a `Z` suffix, so they are one hour (two hours in summer) in the future. They are imported
as published.

Static values:

* `purpose` is always `CAR`
* `has_realtime_data` is always `true`
* `park_and_ride_type` is always `[YES]`, because the publication just contains park and ride sites, but does not set
  `parkingUsageScenario`
* `type` is always `OFF_STREET_PARKING_GROUND`, because `urbanParkingSiteType` is always `offStreetParking`

| Datex II field           | Type                                          | Cardinality | Mapping                | Comment                               |
|--------------------------|-----------------------------------------------|-------------|------------------------|---------------------------------------|
| @type                    | enum                                          | 1           |                        | `xsi:type`, always `UrbanParkingSite` |
| @id                      | string                                        | 1           | uid                    | slug of the name, e.g. `bennemuehlen` |
| @version                 | string                                        | 1           |                        | same for all records                  |
| parkingName.values       | string                                        | 1           | name                   | without `lang` attribute              |
| parkingRecordVersionTime | datetime                                      | 1           | static_data_updated_at | set to the publication time           |
| parkingNumberOfSpaces    | integer                                       | 1           | capacity               |                                       |
| parkingLocation          | [parkingLocation](#parkingLocation)           | 1           |                        |                                       |
| groupOfParkingSpaces     | [groupOfParkingSpaces](#groupOfParkingSpaces) | *           | restrictions           | set at 18 of 70 records               |
| urbanParkingSiteType     | [UrbanParkingSiteType](#UrbanParkingSiteType) | 1           | type                   | always `offStreetParking`             |

### parkingLocation

| Datex II field                                                | Type    | Cardinality | Mapping | Comment                                       |
|---------------------------------------------------------------|---------|-------------|---------|-----------------------------------------------|
| @type                                                         | enum    | 1           |         | `xsi:type`, always `PointLocation`            |
| supplementaryPositionalDescription.locationDescription.values | string  | 1           |         | street and city, e.g. `Misburger Weg, Lehrte` |
| pointByCoordinates.pointCoordinates.latitude                  | numeric | 1           | lat     |                                               |
| pointByCoordinates.pointCoordinates.longitude                 | numeric | 1           | lon     |                                               |

### groupOfParkingSpaces

Each group with `onlyAssignedParking` is mapped to a restriction with the capacity of the group.

| Datex II field                                                         | Type    | Cardinality | Mapping               | Comment                                       |
|------------------------------------------------------------------------|---------|-------------|-----------------------|-----------------------------------------------|
| @groupIndex                                                            | integer | 1           |                       |                                               |
| parkingSpaceBasics.@type                                               | enum    | 1           |                       | always `GroupOfParkingSpaces`                 |
| parkingSpaceBasics.onlyAssignedParking.applicableForUser               | enum    | ?           | restrictions.type     | `handicapped` → `DISABLED`, `women` → `WOMEN` |
| parkingSpaceBasics.onlyAssignedParking.vehicleCharacteristics.fuelType | enum    | ?           | restrictions.type     | `battery` → `CHARGING`                        |
| parkingSpaceBasics.parkingNumberOfSpaces                               | integer | 1           | restrictions.capacity |                                               |
| parkingSpaceBasics.parkingTypeOfGroup                                  | enum    | 1           |                       | `singleParameters` or `statisticsOnly`        |


## Realtime data

Each `parkingRecordStatus` references a `parkingRecord` by id.

| Datex II field                               | Type     | Cardinality | Mapping                  | Comment                                             |
|----------------------------------------------|----------|-------------|--------------------------|-----------------------------------------------------|
| @type                                        | enum     | 1           |                          | `xsi:type`, always `ParkingSiteStatus`              |
| parkingRecordReference.@id                   | string   | 1           | uid                      |                                                     |
| parkingStatusOriginTime                      | datetime | 1           | realtime_data_updated_at | set to the publication time                         |
| parkingOccupancy.parkingNumberOfVacantSpaces | integer  | 1           | realtime_free_capacity   |                                                     |
| groupOfParkingSpacesStatus                   | object   | *           |                          | vacant spaces per group of parking spaces, not used |


## Enumerations

### UrbanParkingSiteType

Mapped to `type` if `parkingLayout` does not give a type. Any other value falls back to `OTHER`.

| Key              | Mapping                   |
|------------------|---------------------------|
| onStreetParking  | ON_STREET                 |
| offStreetParking | OFF_STREET_PARKING_GROUND |
| other            | OTHER                     |
