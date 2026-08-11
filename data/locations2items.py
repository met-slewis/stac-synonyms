#!/usr/bin/env python3
"""
Transform locations.json to STAC items with synonyms extension.
"""

import json
import re
from datetime import datetime

def parse_coordinate(coord_str):
    """Parse coordinate string like '42.42601S' or '173.59920E' to decimal degrees."""
    if not coord_str:
        return None
    
    # Extract number and direction
    match = re.match(r'([0-9.-]+)([NSEW])', coord_str.upper())
    if not match:
        return None
    
    value = float(match.group(1))
    direction = match.group(2)
    
    # Convert to decimal degrees (negative for S and W)
    if direction in ['S', 'W']:
        value = -value
    
    return value

def parse_synonyms(synonyms_str):
    """Parse synonyms JSON string and convert to synonym properties."""
    if not synonyms_str:
        return {}
    
    try:
        synonyms = json.loads(synonyms_str)
    except (json.JSONDecodeError, TypeError):
        return {}
    
    synonym_props = {}
    
    for synonym in synonyms:
        synonym_name = synonym.get('synonym_name', '')
        synonym_type = synonym.get('synonym_type', '')
        
        # Map synonym types to property names
        if synonym_type == 'ICAO':
            synonym_props['synonym:icao_identifier'] = synonym_name
        elif synonym_type == 'WMO':
            synonym_props['synonym:wmo_identifier'] = synonym_name
        elif synonym_type == 'CDS' or synonym_type == 'METSERVICE':
            synonym_props['synonym:cds_identifier'] = synonym_name
        elif synonym_type == 'NIWA_STATION_NUMBER':
            synonym_props['synonym:niwa_station_number'] = synonym_name
        elif synonym_type == 'NIWA_LOCATION_IDENTIFIER':
            synonym_props['synonym:niwa_location_identifier'] = synonym_name
    
    return synonym_props

def generate_squid_id(index):
    """Generate SQUID identifier starting from 1000001."""
    return str(1000001 + index)

def transform_location_to_stac_item(location, index):
    """Transform a single location to a STAC item."""
    
    # Parse coordinates
    lat = parse_coordinate(location.get('latitude'))
    lon = parse_coordinate(location.get('longitude'))
    
    # Skip locations without coordinates
    if lat is None or lon is None:
        return None
    
    # Parse synonyms
    synonym_props = parse_synonyms(location.get('synonyms'))
    
    # Add SQUID identifier
    synonym_props['synonym:squid'] = generate_squid_id(index)
    
    # Add location_feed_nm as ice_identifier
    if location.get('location_feed_nm'):
        synonym_props['synonym:ice_identifier'] = location.get('location_feed_nm')
    
    # Create STAC item
    item = {
        "stac_version": "1.0.0",
        "stac_extensions": [
            "https://stac-extensions.github.io/stac-synonyms/v1.0.0/schema.json"
        ],
        "type": "Feature",
        "id": location.get('location_feed_nm', f'location_{index}'),
        "bbox": [lon, lat, lon, lat],
        "geometry": {
            "type": "Point",
            "coordinates": [lon, lat]
        },
        "properties": {
            "datetime": datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ"),
            "title": location.get('location_name', ''),
            "description": f"{location.get('location_name', '')} - {location.get('location_type', '')}",
            **synonym_props
        },
        "links": [
            {
                "href": f"./item_{location.get('location_feed_nm', index)}.json",
                "rel": "self"
            }
        ],
        "assets": {}
    }
    
    return item

def main():
    """Main transformation function."""
    
    # Read locations.json
    with open('./data/locations.json', 'r') as f:
        locations = json.load(f)
    
    # Transform locations to STAC items
    items = []
    valid_count = 0
    
    for i, location in enumerate(locations):
        item = transform_location_to_stac_item(location, valid_count)
        if item:
            items.append(item)
            valid_count += 1
    
    # Write transformed items
    output_file = './data/stac_items.json'
    with open(output_file, 'w') as f:
        json.dump(items, f, indent=2)
    
    print(f"Transformed {valid_count} locations to STAC items")
    print(f"Output written to {output_file}")
    print(f"Skipped {len(locations) - valid_count} locations without valid coordinates")

if __name__ == '__main__':
    main()