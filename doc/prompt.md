
I am using STAC with these details:

STAC URL: https://stac-simon.tarawera.metcloudservices.com/
Account ID: 838517679222
Region: ap-southeast-2

I need to provide a service from STAC so that it is possible to make a STAC
request with one of any of these ID types as a search parameter.

WMO
ICAO
MDS
WIGOS
ICE
AMPS

ie   https://stac-simon.tarawera.metcloudservices.com/[URI]?WMO=12345

and the return should contain a json payload with _all_ the IDs that match.

another task will be to ingest the data that contains all the matching IDs.  These
will be added into STAC as attribute values to items.   This will effectively
be used as a lookup table, even though it's actually data in attributes
in STAC items

The STAC collection for this lookup could be called synonyms

It may be necessay to use an extension for stac

Please first provide a description of a possible architecture and
what an implementation might look








