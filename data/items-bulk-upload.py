import requests
import json

STAC_URL = "https://stac-simon.tarawera.metcloudservices.com"

# Upload collection
with open('./locations-collection.json') as f:
    collection = json.load(f)
    
response = requests.post(f"{STAC_URL}/collections", json=collection)
print(f"Collection: {response.status_code}")

# Upload items from bulk file
with open('./stac_items.json') as f:
    stac_items = json.load(f)
    
for stac_item in stac_items:
    response = requests.post(
        f"{STAC_URL}/collections/locationsv2/items", 
        json=stac_item
    )
    print(f"Item {stac_item['id']}: {response.status_code}")

print(f"Uploaded {len(stac_items)} items total")

