# ParkAPI Sources

ParkAPI Sources is a collection of converters from several different data sources to normalized ParkAPI data. ParkAPI
does support parking for cars, for bikes and lockers. The data model is based on the original ParkAPI project and tries
to stay compatible to DATEX II Parking Publication Light at any extension of the model.

We support following data sources:


| name                                                                  | data type   | purpose          | type        | uid                           | realtime | comment                                                                               |
|-----------------------------------------------------------------------|-------------|------------------|-------------|-------------------------------|----------|---------------------------------------------------------------------------------------|
| Aachen                                                                | ParkingSite | car              | pull        | `aachen`                      | yes      |                                                                                       |
| Stadtwerke Aalen GmbH                                                 | ParkingSite | car              | pull        | `aalen`                       | yes      |                                                                                       |
| APCOA Services                                                        | ParkingSite | car              | pull        | `apcoa`                       | no       |                                                                                       |
| 24-TOTAL Autohof Leipzig Flughafen                                    | ParkingSite | car              | pull        | `autohof_24_leipzig`          | yes      | address in Regensburg instead of Leipzig (XSD-valid)                                  |
| 24-TOTAL Autohof Wörrstadt                                            | ParkingSite | car              | pull        | `autohof_24_woerrstadt`       | yes      | street and house number swapped, access coordinates not in degrees (XSD-valid)        |
| Deutsche Bahn                                                         | ParkingSite | car & bike       | pull        | `bahn_v2`                     | no       |                                                                                       |
| Stadt Basel                                                           | ParkingSite | car              | pull        | `basel`                       | yes      |                                                                                       |
| B+B Parkhaus GmbH & Co. KG                                            | ParkingSite | car              | push (xlsx) | `bb_parkhaus`                 | no       |                                                                                       |
| Barrierefreie Reisekette Baden-Württemberg: Fahrrad-Parkplätze        | ParkingSite | bike             | pull        | `bfrk_bw_bike`                | no       |                                                                                       |
| Barrierefreie Reisekette Baden-Württemberg: PKW-Parkplätze            | ParkingSite | car              | pull        | `bfrk_bw_car`                 | no       |                                                                                       |
| Barrierefreie Reisekette Baden-Württemberg: PKW-Behindertenparkplätze | ParkingSpot | car              | pull        | `bfrk_bw_car`                 | no       |                                                                                       |
| Stadt Bielefeld                                                       | ParkingSite | car              | pull        | `bielefeld`                   | no       |                                                                                       |
| Stadt Bietigheim-Bissingen                                            | ParkingSite | car              | pull        | `bietigheim_bissingen`        | yes      |                                                                                       |
| Bosch Service Solutions: Parkareal Kinding                            | ParkingSite | car              | pull        | `bosch_kinding`               | yes      |                                                                                       |
| Bosch Service Solutions: Rastpark 24                                  | ParkingSite | car              | pull        | `bosch_rastpark_24`           | yes      |                                                                                       |
| Bosch Service Solutions: Bosch Secure Truck Parking                   | ParkingSite | car              | pull        | `bosch_secure_truck_parking`  | yes      | broken: latitude and longitude swapped (XSD-valid, but implausible)                   |
| Bosch Service Solutions: Autohof Thiersheim                           | ParkingSite | car              | pull        | `bosch_thiersheim`            | yes      | broken: static coordinates 0 / 0 (XSD-valid, but implausible)                         |
| Verkehrsmanagementzentrale Bremen                                     | ParkingSite | car              | pull        | `bremen`                      | yes      |                                                                                       |
| Stadt Buchen                                                          | ParkingSite | car              | push (json) | `buchen`                      | yes      |                                                                                       |
| Florence Knuellwald: Lkw-Parkplatz Christophorus                      | ParkingSite | car              | pull        | `christophorus`               | yes      | broken: newer DATEX II v3 model than declared profile, static invalid even in v3.7    |
| Stadt Dortmund                                                        | ParkingSite | car              | pull        | `dortmund`                    | yes      | invalid DATEX II: empty `owner` elements are treated as missing owner                 |
| Landeshauptstadt Dresden                                              | ParkingSite | car              | pull        | `dresden`                     | yes      |                                                                                       |
| Landeshauptstadt Düsseldorf                                           | ParkingSite | car              | pull        | `duesseldorf`                 | yes      |                                                                                       |
| Stadt Ellwangen                                                       | ParkingSite | car              | push (xlsx) | `ellwangen`                   | no       |                                                                                       |
| Stadt Ellwangen: Sensit                                               | ParkingSite | car              | pull        | `ellwangen_sensit`            | yes      |                                                                                       |
| Stadt Erfurt                                                          | ParkingSite | car              | pull        | `erfurt`                      | yes      | invalid DATEX II: 7 MDM profile violations, e.g. missing `exchange` element           |
| Stadt Esslingen                                                       | ParkingSite | car & motorcycle | push (json) | `esslingen`                   | no       |                                                                                       |
| Stadt Frankfurt am Main                                               | ParkingSite | car              | pull        | `frankfurt`                   | yes      | invalid DATEX II: 3 elements outside Parkraummanagement v3 profile, e.g. forecasts    |
| Stadt Freiburg                                                        | ParkingSite | car              | pull        | `freiburg`                    | yes      |                                                                                       |
| Stadt Freiburg: Behindertenparkplätze mit Sensoren                    | ParkingSpot | car              | pull        | `freiburg_disabled_sensors`   | yes      |                                                                                       |
| Stadt Freiburg: Statische Behindertenparkplätze                       | ParkingSpot | car              | pull        | `freiburg_disabled_static`    | no       |                                                                                       |
| Stadt Freiburg: Park & Ride Parkplätze mit Sensoren                   | ParkingSite | car              | pull        | `freiburg_p_r_sensors`        | yes      |                                                                                       |
| Stadt Freiburg: Park & Ride Statische Parkplätze                      | ParkingSite | car              | pull        | `freiburg_p_r_static`         | no       |                                                                                       |
| Stadt Freiburg: Scanner                                               | ParkingSite | car              | pull        | `freiburg_scanner`            | no       |                                                                                       |
| Freiburger Verkehrs-AG: Fahrradboxen                                  | ParkingSite | bike             | pull        | `freiburg_vag_bike`           | no       |                                                                                       |
| Stadt Friedrichshafen: EasyPark                                       | ParkingSite | car              | push (csv)  | `friedrichshafen_easypark`    | no       |                                                                                       |
| Stadt Friedrichshafen: Sensoren                                       | ParkingSpot | car              | pull        | `friedrichshafen_sensors`     | yes      |                                                                                       |
| GOLDBECK Parking Services                                             | ParkingSite | car              | push (xlsx) | `goldbeck`                    | no       |                                                                                       |
| Stadt Halle (Saale)                                                   | ParkingSite | car              | pull        | `halle`                       | yes      | invalid DATEX II: 7 MDM profile violations, e.g. missing `exchange` element           |
| Hamburg Port Authority: LKW-Parkplätze Hamburger Hafen                | ParkingSite | car              | pull        | `hamburg_port_authority`      | yes      |                                                                                       |
| Stadt Hanau                                                           | ParkingSite | car              | pull        | `hanau`                       | yes      |                                                                                       |
| Stadt Heidelberg                                                      | ParkingSite | car              | pull        | `heidelberg`                  | yes      |                                                                                       |
| Stadt Heidelberg: Behindertenparkplätze                               | ParkingSpot | car              | pull        | `heidelberg_disabled`         | no       |                                                                                       |
| Stadt Heidelberg: EasyPark                                            | ParkingSite | car              | pull        | `heidelberg_easypark`         | no       |                                                                                       |
| Stadt Heilbronn                                                       | ParkingSite | car              | pull        | `heilbronn`                   | yes      |                                                                                       |
| Stadtwerke Heilbronn: GOLDBECK Parking Services                       | ParkingSite | car              | pull        | `heilbronn_goldbeck`          | yes      |                                                                                       |
| Stadt Herrenberg                                                      | ParkingSite | car              | pull        | `herrenberg`                  | yes      |                                                                                       |
| Stadt Herrenberg - Munigrid                                           | ParkingSite | bike             | pull        | `herrenberg_bike`             | no       |                                                                                       |
| PARK SERVICE HÜFNER GmbH + Co. KG                                     | ParkingSite | car              | push (xlsx) | `huefner`                     | no       |                                                                                       |
| Stadt Jena                                                            | ParkingSite | car              | pull        | `jena`                        | no       |                                                                                       |
| Stadt Karlsruhe: PKW-Parkplätze                                       | ParkingSite | car              | pull        | `karlsruhe`                   | yes      |                                                                                       |
| Stadt Karlsruhe: Fahrrad-Abstellanlagen                               | ParkingSite | bike             | pull        | `karlsruhe_bike`              | no       |                                                                                       |
| TechnologieRegion Karlsruhe: Busparkplätze                            | ParkingSite | car              | pull        | `karlsruhe_bus`               | no       |                                                                                       |
| TechnologieRegion Karlsruhe: Wohnmobilparkplätze                      | ParkingSite | car              | pull        | `karlsruhe_caravan`           | no       |                                                                                       |
| Stadt Karlsruhe: Behindertenparkplätze                                | ParkingSpot | car              | pull        | `karlsruhe_disabled`          | yes      |                                                                                       |
| TechnologieRegion Karlsruhe: Motorradparkplätze                       | ParkingSite | motorcycle       | pull        | `karlsruhe_motorcycle`        | no       |                                                                                       |
| TechnologieRegion Karlsruhe: Parken und Mitfahren                     | ParkingSite | car              | pull        | `karlsruhe_p_m`               | no       |                                                                                       |
| TechnologieRegion Karlsruhe: Park and Ride                            | ParkingSite | car              | pull        | `karlsruhe_p_r`               | yes      |                                                                                       |
| TechnologieRegion Karlsruhe: LKW-Parkplätze                           | ParkingSite | car              | pull        | `karlsruhe_truck`             | no       |                                                                                       |
| Stadt Kassel                                                          | ParkingSite | car              | pull        | `kassel`                      | yes      |                                                                                       |
| Gemeinde Keltern                                                      | ParkingSite | car              | push (xlsx) | `keltern`                     | no       |                                                                                       |
| Kienzler: Bike and Ride                                               | ParkingSite | bike & item      | pull        | `kienzler_bike_and_ride`      | yes      |                                                                                       |
| Kienzler: Karlsruhe                                                   | ParkingSite | bike & item      | pull        | `kienzler_karlruhe`           | yes      |                                                                                       |
| Kienzler: Neckarsulm                                                  | ParkingSite | bike & item      | pull        | `kienzler_neckarsulm`         | yes      |                                                                                       |
| Kienzler: Offenburg                                                   | ParkingSite | bike & item      | pull        | `kienzler_offenburg`          | yes      |                                                                                       |
| Kienzler: RadSafe                                                     | ParkingSite | bike & item      | pull        | `kienzler_rad_safe`           | yes      |                                                                                       |
| Kienzler: Stuttgart                                                   | ParkingSite | bike & item      | pull        | `kienzler_stuttgart`          | yes      |                                                                                       |
| Kienzler: Ulm                                                         | ParkingSite | bike & item      | pull        | `kienzler_ulm`                | yes      |                                                                                       |
| Kienzler: VRN                                                         | ParkingSite | bike & item      | pull        | `kienzler_vrn`                | yes      |                                                                                       |
| Kienzler: VVS                                                         | ParkingSite | bike & item      | pull        | `kienzler_vvs`                | yes      |                                                                                       |
| Stadt Köln                                                            | ParkingSite | car              | pull        | `koeln`                       | yes      |                                                                                       |
| Konstanz                                                              | ParkingSite | car              | pull        | `konstanz`                    | yes      |                                                                                       |
| Stadt Konstanz: Fahrrad-Abstellanlagen                                | ParkingSite | bike             | pull        | `konstanz_bike`               | no       |                                                                                       |
| Stadt Konstanz: Behindertenparkplätze                                 | ParkingSpot | car              | pull        | `konstanz_disabled`           | no       |                                                                                       |
| STARTRAIFF: KRAVAG Truck Parking                                      | ParkingSite | car              | pull        | `kravag`                      | yes      | invalid DATEX II: too long descriptions (not imported), UTC times without timezone    |
| Ladenburg: Parkraumcheck                                              | ParkingSite | car              | push (json) | `ladenburg_parkraumcheck`     | no       |                                                                                       |
| LBV.SH: LKW-Stellplätze auf BAB-Rastanlagen in Schleswig-Holstein     | ParkingSite | car              | pull        | `lbv_sh`                      | yes      | broken: static DATEX II has no coordinates and lacks 3 mandatory ITP elements         |
| Landeshauptstadt Magdeburg                                            | ParkingSite | car              | pull        | `magdeburg`                   | yes      |                                                                                       |
| Landeshauptstadt Magdeburg: ifak                                      | ParkingSite | car              | pull        | `magdeburg_ifak`              | yes      | invalid DATEX II: missing `modelBaseVersion`, negative occupancy values               |
| Stadt Mannheim                                                        | ParkingSite | car              | push (json) | `mannheim`                    | yes      |                                                                                       |
| Stadt Nagold: Fahrrad-Abstellanlagen                                  | ParkingSite | bike             | push (json) | `nagold_bike`                 | no       |                                                                                       |
| Stadt Neckarsulm: PKW-Parkplätze                                      | ParkingSite | car              | push (csv)  | `neckarsulm`                  | no       |                                                                                       |
| Stadt Neckarsulm: Fahrrad-Abstellanlagen                              | ParkingSite | bike             | push (csv)  | `neckarsulm_bike`             | no       |                                                                                       |
| NRW.Mobidrom: Behindertenparkplätze NRW                               | ParkingSite | car              | pull        | `nrw_disabled`                | no       | broken: JSON Parking Publication light instead of the declared DATEX II 2.3 XML       |
| Stadt Nürnberg                                                        | ParkingSite | car              | pull        | `nuernberg`                   | yes      |                                                                                       |
| Markt Oberstdorf                                                      | ParkingSite | car              | pull        | `oberstdorf`                  | yes      |                                                                                       |
| Technische Betriebe Offenburg                                         | ParkingSite | car              | pull        | `offenburg`                   | yes      |                                                                                       |
| Open-Data-Plattform öV Schweiz                                        | ParkingSite | car              | pull        | `opendata_swiss`              | no       |                                                                                       |
| P + M Baden-Württemberg                                               | ParkingSite | car              | pull        | `p_m_bw`                      | yes      |                                                                                       |
| P + M Sensade                                                         | ParkingSite | car              | pull        | `p_m_sensade`                 | yes      |                                                                                       |
| P + M Sensade                                                         | ParkingSpot | car              | pull        | `p_m_sensade`                 | no       |                                                                                       |
| ivm: P+R Hessen                                                       | ParkingSite | car              | pull        | `p_r_hessen`                  | yes      | broken: DATEX II v3 root element is `PayloadPublication` instead of `payload`         |
| ParkRaumCheck: Kehl                                                   | ParkingSite | car              | push (json) | `park_raum_check_kehl`        | no       |                                                                                       |
| ParkRaumCheck: Sachsenheim                                            | ParkingSite | car              | push (json) | `park_raum_check_sachsenheim` | no       |                                                                                       |
| Parkraumgesellschaft Baden-Württemberg                                | ParkingSite | car              | pull        | `pbw`                         | yes      |                                                                                       |
| Stadt Pforzheim                                                       | ParkingSite | car              | push (json) | `pforzheim`                   | no       |                                                                                       |
| Baden-Württemberg: Parken und Mitfahren                               | ParkingSite | car              | push (xlsx) | `pum_bw`                      | no       |                                                                                       |
| Radolfzell                                                            | ParkingSite | car              | push (json) | `radolfzell`                  | no       |                                                                                       |
| RadVIS Baden-Württemberg (experimental)                               | ParkingSite | bike & item      | pull        | `radvis_bw`                   | no       |                                                                                       |
| Stadt Reutlingen: PKW-Parkplätze                                      | ParkingSite | car              | push (csv)  | `reutlingen`                  | no       |                                                                                       |
| Stadt Reutlingen: Fahrrad-Abstellanlagen                              | ParkingSite | bike             | push (csv)  | `reutlingen_bike`             | no       |                                                                                       |
| Stadt Reutlingen: Behindertenparkplätze                               | ParkingSpot | car              | push (csv)  | `reutlingen_disabled`         | no       |                                                                                       |
| Stadt Stuttgart                                                       | ParkingSite | car              | push (xml)  | `stuttgart`                   | yes      |                                                                                       |
| Toll Collect: Truck Parking                                           | ParkingSite | car              | pull        | `toll_collect`                | yes      |                                                                                       |
| Stadtwerke Trier                                                      | ParkingSite | car              | pull        | `trier`                       | yes      | 2 of 29 records without coordinates or capacity are not imported (XSD-valid)          |
| ENMO: Trucklounge Ecopark                                             | ParkingSite | car              | pull        | `trucklounge_ecopark`         | yes      | broken: no capacity, latitude and longitude swapped (XSD-valid)                       |
| Stadt Ulm                                                             | ParkingSite | car              | pull        | `ulm`                         | yes      |                                                                                       |
| Stadt Ulm: E-Quartiershubs Sensors                                    | ParkingSite | car              | pull        | `ulm_sensors`                 | yes      |                                                                                       |
| Stadt Ulm: E-Quartiershubs Sensors                                    | ParkingSpot | car              | pull        | `ulm_sensors`                 | yes      |                                                                                       |
| Velobrix                                                              | ParkingSite | bike             | pull        | `velobrix`                    | yes      |                                                                                       |
| Verkehrsverbund Großraum Nürnberg                                     | ParkingSite | car              | pull        | `vgn`                         | yes      |                                                                                       |
| Verkehrsmanagementzentrale Niedersachsen: Park and Ride               | ParkingSite | car              | pull        | `vmz_niedersachsen`           | yes      | timestamps are local time marked as UTC, so they are in the future (XSD-valid)        |
| Verkehrsverbund Rhein-Neckar GmbH: P+R Parkplätze                     | ParkingSite | car              | pull        | `vrn_p_r`                     | yes      |                                                                                       |
| Verband Region Stuttgart: Bondorf                                     | ParkingSite | car              | pull        | `vrs_bondorf`                 | yes      |                                                                                       |
| Verband Region Stuttgart: Kirchheim                                   | ParkingSite | car              | pull        | `vrs_kirchheim`               | yes      |                                                                                       |
| Verband Region Stuttgart: Neustadt                                    | ParkingSite | car              | pull        | `vrs_neustadt`                | yes      |                                                                                       |
| Verband Region Stuttgart: Park and Ride                               | ParkingSite | car              | push (xlsx) | `vrs-p-r`                     | no       |                                                                                       |
| Verband Region Stuttgart: Vaihingen                                   | ParkingSite | car              | pull        | `vrs_vaihingen`               | yes      | realtime data has not been updated since 2024-07-10                                   |
| Landeshauptstadt Wiesbaden                                            | ParkingSite | car              | pull        | `wiesbaden`                   | yes      | invalid DATEX II: opening times use `00:00` instead of `00:00:00`                     |
| Stadt Wuppertal                                                       | ParkingSite | car              | pull        | `wuppertal`                   | yes      |                                                                                       |
| Zippel Logistik: LKW-Parkplatz Dummerstorf                            | ParkingSite | car              | pull        | `zippel`                      | yes      | implausible data: address in Hamburg, street and house number swapped                 |
| Parkleitsystem Stadt Zürich                                           | ParkingSite | car              | pull        | `zuerich`                     | yes      |                                                                                       |


New converters for new sources are always welcome, please have a look at "Contribute" below.


## Install

ParkAPI Sources is a python module published at [PyPI](https://pypi.org/project/parkapi-sources/). Therefore, you can install it by

```shell
pip install parkapi-sources
```

If your project uses [uv](https://docs.astral.sh/uv/), add parkapi-sources as a dependency instead:

```shell
uv add parkapi-sources
```

This adds it to your `pyproject.toml` and pins it in your `uv.lock`. To pull in a newer release later, run
`uv lock --upgrade-package parkapi-sources` (or `uv add parkapi-sources@latest`).

If you use parkapi-sources in a project, we recommend to fix the version. As long as parkapi-sources is beta, breaking
changes might be introduced on minor version level (like: change from 0.1.1 to 0.2.0). As soon as 1.0 is released, we
will follow [Semantic Versioning](https://semver.org), which means that breaking changes will just appear on major version changes
(like: change from 1.1.2 to 2.0.0). You can expect a lot of changes in the minor version level, as any new converter is
a new feature.


## Usage

Your starting point is always the `ParkAPISources` where all Sources are registered.

```python
from parkapi_sources import ParkAPISources

my_sources = ParkAPISources()
```

`ParkAPISources` accepts following parameters:

- `config: Optional[dict] = None` is a dictionary for config values, especially secrets.
- `converter_uids: Optional[list[str]] = None` is used for loading just the converter uids you want to load
- `no_pull_converter: bool = False` is used for limiting converters to pull converters
- `no_push_converter: bool = False` is used for limiting converters to push converters
- `custom_converters: list[BaseConverter] = None` is used for additional custom converters


### Configuration

Config values are mostly individual for specific converters: if there are required config values, they are defined at
the converter definition right at the top:

```
required_config_keys = ['MY_SECRET']
```

`ParkAPISources` offers a method to check if all config values are set:

```python
from parkapi_sources import ParkAPISources

my_sources = ParkAPISources()
my_sources.check_credentials()
```

If not all config values are set, a `MissingConfigException` is thrown. It's recommended to run this check after
initializing the module to prevent exceptions during runtime.

Besides converter-individual config values, there are two global values which can be used to configure the source of
GeoJSON files. Per default, static GeoJSON files are fetched from this repository. This behaviour can be changed:

- `STATIC_GEOJSON_BASE_URL` defines another base URL for GeoJSON files
- `STATIC_GEOJSON_BASE_PATH` defines a lokal path instead, so the application will load files locally without network
  requests

All HTTP requests are sent with the User-Agent `ParkApiSources/{version}`, where `{version}` is the released package
version, or `dev` if ParkAPI Sources is not installed from a release build. You can override it:

- `USER_AGENT` defines a custom User-Agent header for all requests


### Use converters

After initializing, you will find all initialized converters at `ParkAPISources.converter_by_uid`. As the input is very
different, so are the methods you have to use. In general, you can differ between two major strategies,
pull- and push-converters. Also, each converter has to define which data it provides by using the corresponding parent
classes, currently `ParkingSite` for parking sites and `ParkingSpot` for parking spots


### Pull converters

Pull converters are responsible for getting data from an external data source. This can be an REST endpoints as well as
HTML which is scraped. Pull converters always split up in static and realtime data, because at most sources, this is
not the same. Each pull converter has at least a method for static parking sites, or two if it supports realtime data.
For `ParkingSite`s, it's

1) `get_static_parking_sites(self) -> tuple[list[StaticParkingSiteInput], list[ImportParkingSiteException]]:`
2) `get_realtime_parking_sites(self) -> tuple[list[RealtimeParkingSiteInput], list[ImportParkingSiteException]]:`

For `ParkingSpot`s, it's

1) `get_static_parking_spots(self) -> tuple[list[StaticParkingSpotInput], list[ImportParkingSpotException]]:`
2) `get_realtime_parking_spots(self) -> tuple[list[RealtimeParkingSpotInput], list[ImportParkingSpotException]]:`


### Push converters

Push converters are responsible to handle data which is pushed to the service using defined endpoints. Usually, these
converters are used as a handler behind HTTP endpoints, but of course you can use them in other ways, too, for example
command line scripts.

Push converters always handle specific formats, therefore, there are multiple types of push converters. All push
converters return a `tuple[list[StaticParkingSiteInput | RealtimeParkingSiteInput], list[ImportParkingSiteException]]`,
therefore they decided based on the given data if it's static or realtime data they got - or even both, then each
dataset ends up in two entries in the first list.

1) A `CsvConverter` handles CSV files: `handle_csv_string(self, data: StringIO)`
2) A `JsonConverter` handles JSON based data: `handle_json(self, data: dict | list)`
3) A `XlsxConverter` handles XMLX data: `def handle_xlsx(self, workbook: Workbook)` parsed by `openpyxl`
4) A `XmlConverter` handles XML data: `def handle_xml(self, root: Element)` parsed by `lxml`


### Results

At `webapp/models/parking_site_inputs.py`, you can find the definition of `StaticParkingSiteInput` and
`RealtimeParkingSiteInput`. These `dataclasses` are also [`validataclasses`](https://pypi.org/project/validataclass/), so you can be sure that the data
you get is validated.


### Patch data with local files

If `PARK_API_PARKING_SITE_PATCH_DIR` for parking sites or `PARK_API_PARKING_SPOT_PATCH_DIR` for parking spots is set,
all pull converters will check if there is a JSON file in this directory called `source_uid.json` (replace `source_uid`
with the source you want to patch). It expects a ParkAPI JSON format with `uid` as the only required field. A file
might look like this:

```
{
  "items": [
    {
      "uid": "my-uid",
      "name": "New name"
    }
  ]
}

```

If you develop a pull converter, make sure to use `apply_static_patches()` on your parking site or parking spot list.


### Debugging

In order to debug ParkAPI Sources, there are two config values which can be used to dump all the requests. Before doing
this, please keep in mind that this might end into a lot of data on your disk, especially in case of realtime enabled
sources. Please also keep in mind that dumps will contain credentials in case of sources with credentials, so please
handle this data the same way as you handle passwords.

Two config values are required for enabling debugging:

- `DEBUG_SOURCES` should be a list of source uids which should be debugged
- `DEBUG_DUMP_DIR` is the directory where the requests get dumped to

Setting these two values will make ParkAPI Sources save all requests in
`{DEBUG_DUMP_DIR}/{source_uid}/{datetime}-{type}`, with type:

- `metadata`: Metadata like url, http method, http status, request and response headers and request body
- `response-body`: The response body

With this data, you can start a deeper analysis why things don't work as expected.


## Contribute

### Report bugs

As ParkAPI-Sources integrates a lot of external data sources, sometimes without a proper definition, converters might
run into issues because of changes on the data source side. If you see that happening, please add a bug report at the
[issues](https://github.com/ParkenDD/parkapi-sources-v3/issues). If possible, please add the data which fails.


### Contribute new source data

If you see a nice data source which is not covered by ParkAPI-sources, you can always create a feature request at our
[issues](https://github.com/ParkenDD/parkapi-sources-v3/issues). If you do so, please add the data you found, so we can actually build
the converter. If possible, please try to find out a licence, too.


### Write a new Converters

We always welcome merge requests with new converters. A merge request should contain the following:

* MIT licenced code
* A converter which validates the input in a way that the output follows the data model
* A test with example data to ensure that the converter works with current data


## Write a new converter

First you have to determine which type of converter you need. If you get the data from an endpoint, you will need a
`PullConverter`, if you have a file you want to push via HTTP or CLI, you need a `PushConverter`.


### Write the converter

In order to write a converter, you need a directory at `converters`. Please name your directory in a way that it points
to the actual converter you will write. If it's just one converter, the `uid` is usually the best approach.

At `converters/your-converter`, you will at least need a `converter.py` and an `__init__.py`. In most cases, you will
also need some `validataclasses` you can put in `models.py`. Validation is crucial in this library, because the users
of this library should not think invalid data. Additionally, if you have very specific new data types, you can write
new `validataclass` validators you can usually put in `validators.py`.

If you develop a pull converter, make sure to use `apply_static_patches()` on your parking site or parking spot list.

### Testing the converter

In order to proof that the validator works, we need to test the basic functionality. In order to do this, we need a
snapshot of the data which should be integrated. Common place for this data is
`tests/converters/data/filename-starting-with-uid.ending`. This data should be used in one or multiple tests (in
several cases two tests, one for static, one for realtime data) stored at `tests/converters/uid_test.py`.

If you test a `PullConverter`, you will need no mock requests. This can be done using the fantastic
[`requests_mock`](https://pypi.org/project/requests-mock/) library.

The `validate_*_inputs()` helpers in `tests/converters/helper.py` validate the converter results and compare them
against a [`syrupy`](https://pypi.org/project/syrupy/) snapshot stored as JSON at `tests/converters/__snapshots__/`.
Timestamps which converters set to the current time are replaced by `<now>`. When you add a converter or
intentionally change its output, (re-)generate the snapshots and review the resulting diff:

```bash
uv run pytest tests/converters/uid_test.py --snapshot-update
```

If your converter uses static GeoJSON data, put the GeoJSON file at `tests/converters/data/static_geojson/uid.geojson`.

If you created new validators, these should be tested with different inputs. Usually, `pytest.parametrize` is a nice
approach to do this.


### Migrate a converter

If you want to migrate a v1 or v2 converter, you can re-use some of the code. There is a paradigm change, though:
`parkapi-source-v3` enforces a strict validation after transforming the data, while v1 and v2 converters don't.
ParkAPI v1 / v2 converters are always pull converters, so the base class is always `PullConverter`.

Instead of defining `POOL`, you will set `source_info` at the same place. Attributes are almost the same, except for
`id` was renamed to `uid`, and there is the new attribute `has_realtime_data`, which has to be set.

ParkAPI v1 and v2 used two methods for static and realtime data, just as `parkapi-sources-v3`:

- the old static data handling `def get_lot_infos(self) -> List[LotInfo]:` is
  `get_static_parking_sites(self) -> tuple[list[StaticParkingSiteInput], list[ImportParkingSiteException]]:` in
  `parkapi-sources-v3`.
- the old realtime data handling`def get_lot_data(self) -> List[LotData]:` is
  `def get_realtime_parking_sites(self) -> tuple[list[RealtimeParkingSiteInput], list[ImportParkingSiteException]]:` in
  `parkapi-sources-v3`.

The result objects have quite the same idea, too:

- `LotInfo` gets `StaticParkingSiteInput`
- `LotData` gets `RealtimeParkingSiteInput`

There's also a helper for scraped content: before, there was `self.request_soup(self.POOL.public_url)` in order to get
a `BeautifulSoup` element. Now, there is a helper mixin called `PullScraperMixin`. You can use it this way:

```
class MyPullConverter(PullConverter, PullScraperMixin):
```

Additionally, there is another mixin for the GeoJSON files you already know from v1 and v2 converters:
`StaticGeojsonDataMixin`. Using this, you can just define the static data method this way:

```
    def get_static_parking_sites(self) -> tuple[list[StaticParkingSiteInput], list[ImportParkingSiteException]]:
        return self._get_static_parking_site_inputs_and_exceptions(source_uid=self.source_info.uid)
```

The default location for GeoJSON files is a [separate repository](https://github.com/ParkenDD/parkapi-static-data).

Please keep in mind that you will have to add tests for the migrated scraper.


### Linting

As we try to keep a consistent code style, please lint your code before creating the merge request. We use `ruff` for
linting and formatting. There is Makefile target to do both: `make lint`. It runs the following commands:

```bash
ruff format ./src ./tests
ruff check --fix ./src ./tests
```

This project uses [uv](https://docs.astral.sh/uv/) for dependency management. Set up the development
environment (creating a virtualenv and installing all runtime and dev dependencies from the lockfile) with:

```bash
uv sync
```

You can then run the linting and formatting tools through uv:

```bash
uv run ruff format ./src ./tests
uv run ruff check --fix ./src ./tests
```


### Make your new converter available

All available converters should be registered at the `ParkAPISources` class in order to make them accessible for users
of this library, so please register your converter there. The new converter should also be added to the table in this
README.md file.


### Release process

If you created a merge request, the maintainers will review your code. If everything is fine, it will be merged to
`main`, and a new release will be created soon. As written above, we follow SemVer, so any new converter will add plus
one to the minor version. In order to use this new release, please keep in mind to update the version in the
dependency manager you use.


## Licence

This library is under MIT licence. Please look at `LICENCE.txt` for details.
