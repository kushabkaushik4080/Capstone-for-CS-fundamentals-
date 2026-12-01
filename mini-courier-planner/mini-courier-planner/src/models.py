from dataclasses import dataclass

@dataclass
class Parcel:
    parcel_id: str
    priority_tier: int
    deadline_hours: int
    weight: int
    value: int
    destination_id: int

    @classmethod
    def from_dict(cls, data):
        return cls(**data)
