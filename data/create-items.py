import json

# Read synonyms data
with open('synonyms.json', 'r') as f:
    synonyms_data = json.load(f)

stac_items = []

# Convert synonyms.json to STAC Items
for location in synonyms_data:
    item_id = location["location"].lower().replace(" ", "-").replace("(", "").replace(")", "")
    stac_item = {
        "stac_version": "1.0.0",
        "stac_extensions": ["https://stac-extensions.github.io/stac-synonyms/v1.0.0/schema.json"],
        "type": "Feature",
        "id": item_id,
        "collection": "locations",
        "geometry": {
            "type": "Point",
            "coordinates": [0, 0]
        },
        "bbox": [0, 0, 0, 0],
        "properties": {
            "datetime": "2024-01-01T00:00:00Z",
            "title": location["location"]
        },
        "assets": {
            "metadata": {
                "href": f"https://stac-simon.tarawera.metcloudservices.com/collections/locations/items/{item_id}",
                "type": "application/json",
                "roles": ["metadata"]
            }
        },
        "links": [
            {
                "rel": "self",
                "href": f"https://stac-simon.tarawera.metcloudservices.com/collections/locations/items/{item_id}"
            },
            {
                "rel": "collection",
                "href": "https://stac-simon.tarawera.metcloudservices.com/collections/locations"
            }
        ]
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
    
    stac_items.append(stac_item)

# Write bulk items file
with open('location-items-bulk.json', 'w') as f:
    json.dump(stac_items, f, indent=2)

print(f"Created {len(stac_items)} STAC items in location-items-bulk.json")
