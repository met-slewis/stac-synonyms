
I need to transform the json file ./data/locations.json

location.json is a list of objects, each object is a location.

each location needs to be transformed so that has the structure in the example item file ./examples/item.json

the synonyms attribute in the locations.json will need to be parsed to create the 
  "properties": {
    "datetime": "2020-12-11T22:38:32Z",
    "synonym:squid": "1000001",
    "synonym:icao_identifier": "NZWN",
    "synonym:wmo_identifier": "93439",
    "synonym:cds_identifier": "SNZ000001"
    ...
    ...
  },
section.

the field 'location_feed_nm' should become a new synonym   synonym:ice_identifier

squid is an auto-incrementing number starting at 1000001

NZKIT -> nzkit_identifier
ICAO -> icao_identifier
WMO -> wmo_identifier

etc etc

The geometry should be type 'point'


"geometry": {
      "type": "Point",
      "coordinates": [
        0,
        0
      ]

where the coordinate values are taken from 'latitude' and 'longitude'

Please create a python script to do this transformation, it can be called ./data/locations2items.py


