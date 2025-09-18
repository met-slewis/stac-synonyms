# Synonyms Extension Specification

- **Title:** Synonyms Specifications
- **Identifier:** <https://stac-extensions.github.io/stac-synonyms/v1.0.0/schema.json>
- **Field Name Prefix:** synonym
- **Scope:** Item, Collection, Assets
- **Extension [Maturity Classification](https://github.com/radiantearth/stac-spec/tree/master/extensions/README.md#extension-maturity):** Proposal
- **Owner**: @drandyziegler

This document explains the Synonym Extension to the [SpatioTemporal Asset Catalog](https://github.com/radiantearth/stac-spec) (STAC) specification.
Many different labelling schemes are in use that refer to the exact same object and/or location. The objects can be weather or 
ocean observing station that are stationary or moving. Also the labels can refer to a spatial definition on earth such as a 
point or a shape.

- Examples:
  - [Item example](examples/item.json): Shows the basic usage of the extension in a STAC Item
  - [Collection example](examples/collection.json): Shows the basic usage of the extension in a STAC Collection
- [JSON Schema](json-schema/schema.json)
- [Changelog](./CHANGELOG.md)

## Fields

The fields in the table below can be used in these parts of STAC documents:

- [ ] Catalogs
- [x] Collections
- [x] Item Properties (incl. Summaries in Collections)
- [x] Assets (for both Collections and Items, incl. Item Asset Definitions in Collections)
- [ ] Links

| Field Name                     | Type           | Description                                                                                 |
|-------------------------------|----------------|---------------------------------------------------------------------------------------------|
| synonym:squid       | string         | **REQUIRED**. Number used to link to same label in all other naming schemes                 |
| synonym:icao_identifier        | string         | ICAO labelling scheme with a 4 letter number, e.g. NZWN                                     |
| synonym:wmo_identifier         | string         | WMO labelling scheme with a 5 digit number, e.g. 93439                                      |
| synonym:cds_identifier         | string         | CDS labelling scheme `Siinnnnnn`, e.g. SNZ00001                                             |
| synonym:niwa_station_number    | string         | NIWA SIMS station number, e.g. 142725                                                       |
| synonym:niwa_location_identifier | string       | NIWA location ID as used in SIMS URL, e.g. 9018                                             |
| synonym:scheme                 | string (enum)  | The naming scheme used for the identifier. Allowed values: `ICAO`, `WMO`, `CDS`, `SQUID`, `NIWA_STATION_NUMBER`, `NIWA_LOCATION_IDENTIFIER` |


### Additional Field Information

#### synonym:squid

The field `synonym:squid` will start labelling stations and locations starting with a value of 
1,000,000 and then incrementing values for each new identifier required.

#### synonym:scheme

The `synonym:scheme` must be one of the following enumerated string values:

- `ICAO` — International Civil Aviation Organization scheme (e.g., NZWN)
- `WMO` — World Meteorological Organization scheme (e.g., 93439)
- `CDS` — Climate Data Store scheme (e.g., SNZ00001)
- `SQUID` — Synonyms extension unique identifier scheme (e.g., 1000000)
- `NIWA_STATION_NUMBER` — NIWA SIMS station number (e.g., 142725)
- `NIWA_LOCATION_IDENTIFIER` — NIWA location ID as used in SIMS URL (e.g., 9018)

This field describes which naming scheme is being used within a dataset as identifier.

## Contributing

All contributions are subject to the
[STAC Specification Code of Conduct](https://github.com/radiantearth/stac-spec/blob/master/CODE_OF_CONDUCT.md).
For contributions, please follow the
[STAC specification contributing guide](https://github.com/radiantearth/stac-spec/blob/master/CONTRIBUTING.md) Instructions
for running tests are copied here for convenience.

### Running tests

The same checks that run as checks on PR's are part of the repository and can be run locally to verify that changes are valid. 
To run tests locally, you'll need `npm`, which is a standard part of any [node.js installation](https://nodejs.org/en/download/).

First you'll need to install everything with npm once. Just navigate to the root of this repository and on 
your command line run:
```bash
npm install
```

Then to check markdown formatting and test the examples against the JSON schema, you can run:
```bash
npm test
```

This will spit out the same texts that you see online, and you can then go and fix your markdown or examples.

If the tests reveal formatting problems with the examples, you can fix them with:
```bash
npm run format-examples
```
