
Please create a python script that transforms each item
in the list of items in 'data/stac_items_short.json'
and creates a new list of items.
Each item has an 'ids' section that has the ids from
the original 'properties' section.  The "synonym:" part of the name should
be removed.  Also the "_identifier" should be removed if there.
the geometry section should be included as is.
nothing else should be added to the new object

