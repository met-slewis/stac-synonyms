#!/usr/bin/env python3
import json
import jsonschema

# Load schema and data
with open('./json-schema/schema.json') as f:
    schema = json.load(f)

with open('./data/stac_items.json') as f:
    items = json.load(f)

# Validate first few items
errors = []
for i, item in enumerate(items[:5]):
    try:
        jsonschema.validate(item, schema)
        print(f"Item {i}: VALID")
    except jsonschema.ValidationError as e:
        print(f"Item {i}: INVALID - {e.message}")
        errors.append((i, e.message))

if errors:
    print(f"\nFound {len(errors)} validation errors in sample")
else:
    print("\nAll sample items are valid!")