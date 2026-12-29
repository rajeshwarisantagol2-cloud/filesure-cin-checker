
from validator import validate_identifier

samples = [
    "L17110MH1973PLC019786",
    "U72900KA2020PTC134567",
    "AAA-1234",
    "INVALID123",
    "",
]

for sample in samples:
    result = validate_identifier(sample)

    print("\nInput:", sample)
    print("Valid:", result["valid"])
    print("Type:", result["entity_type"])
    print("Errors:", result["errors"])
