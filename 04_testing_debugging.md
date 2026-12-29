# 04 – Testing and Debugging

## Sample inputs used
- `L17110MH1973PLC019786`
- `U72900KA2020PTC134567`
- `AAA-1234`
- `INVALID123`

## Checks performed
- Tested valid-looking CIN formats.
- Tested an LLPIN format.
- Tested an invalid identifier.
- Tested the Flask API response.
- Tested the browser interface and result counts.
- Tested CSV export.

## Observed limitation
The tests confirm the application's format-checking behaviour. They do not confirm that sample identifiers correspond to real entities in MCA records.
