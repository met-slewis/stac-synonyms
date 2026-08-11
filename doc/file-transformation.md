

please create a python script that reads data/locations.json and transforms it, taking the 'synonyms' attribute and transforming it into a schema as follows
"location" : [
"synonyms" : [
  {
    "scheme": "ICAO",
    "id": "NZAA"
  },
  {
    "scheme": "WIGOS",
    "id": "0-20000-0-93437"
  },
  {
    "scheme": "WMO",
    "id": "93437"
  },
  {
    "scheme": "Raglan",
    "id": "RAG123"
  },
  {
    "scheme": "ICE_Sxx",
    "id": "S12"
  },
  {
    "scheme": "AMPS",
    "id": "AMPS456"
  },
  {
    "scheme": "MDS_ICAO_LIKE",
    "id": "NZMD01"
  }
]
]

each object in the orginal file becomes a new location, each location has a list of synonyms.

in the new file, for the scheme attribute value use synonym_type and for the id attribute value use the synonmym_name attribute

also add another scheme where 'scheme' is "ICE" and 'id' is from the 'location_feed_nm' attribute.

save to a new file called synonyms.json

