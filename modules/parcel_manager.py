import json
from config import PARCELS_FILE, PRIORITY_RANK


def load_parcels():
    with open(PARCELS_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    capacity = data["vehicle_capacity"]
    parcels = data["parcels"]

    if not isinstance(capacity, int) or capacity <= 0:
        raise ValueError("Vehicle capacity must be a positive integer.")

    seen_ids = set()
    for parcel in parcels:
        required = {
            "id", "weight", "value", "deadline_hours", "priority", "location"
        }
        missing = required - parcel.keys()
        if missing:
            raise ValueError(f"Parcel {parcel.get('id', '?')} is missing: {missing}")
        if parcel["id"] in seen_ids:
            raise ValueError(f"Duplicate parcel ID: {parcel['id']}")
        seen_ids.add(parcel["id"])

        if not isinstance(parcel["weight"], int) or parcel["weight"] <= 0:
            raise ValueError(f"Invalid weight for {parcel['id']}")
        if parcel["value"] < 0 or parcel["deadline_hours"] < 0:
            raise ValueError(f"Invalid value/deadline for {parcel['id']}")
        if parcel["priority"] not in PRIORITY_RANK:
            raise ValueError(f"Unknown priority for {parcel['id']}")

    return capacity, parcels
