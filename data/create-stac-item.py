
def create_stac_item(location):
    stac_item = {
        "stac_version": "1.0.0",
        "stac_extensions": ["https://stac-extensions.github.io/stac-synonyms/v1.0.0/schema.json"],
        "type": "Feature",
        "id": location["location"].lower().replace(" ", "-").replace("(", "").replace(")", ""),
        "collection": "locations",
        "geometry": {
            "type": "Point",
            "coordinates": [0, 0]
        },
        "bbox": [0, 0, 0, 0],
        "properties": {
            "datetime": "2024-01-01T00:00:00Z",
            "title": location["location"]
        }
    }
    
    # Add synonym fields
    for synonym in location["synonyms"]:
        scheme = synonym["scheme"].lower()
        if scheme == "squid":
            stac_item["properties"]["synonym:squid_identifier"] = synonym["id"]
        elif scheme == "icao":
            stac_item["properties"]["synonym:icao_identifier"] = synonym["id"]
        elif scheme == "wmo":
            stac_item["properties"]["synonym:wmo_identifier"] = synonym["id"]
        elif scheme in ["cds", "metservice"]:
            stac_item["properties"]["synonym:cds_identifier"] = synonym["id"]

    return stac_item


