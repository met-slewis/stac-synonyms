import json

# Read STAC items
with open('stac_items.json', 'r') as f:
    stac_items = json.load(f)

simple_items = []

for item in stac_items:
    # Extract synonym properties and remove "synonym:" prefix and "_identifier" suffix
    ids = {}
    for key, value in item['properties'].items():
        if key.startswith('synonym:'):
            clean_key = key.replace('synonym:', '').replace('_identifier', '')
            ids[clean_key] = value
    
    # Create simple object with ids and geometry only
    simple_item = {
        'ids': ids,
        'geometry': item['geometry']
    }
    
    simple_items.append(simple_item)

# Write simple items
with open('simple_items.json', 'w') as f:
    json.dump(simple_items, f, indent=2)

print(f"Transformed {len(simple_items)} items to simple_items.json")