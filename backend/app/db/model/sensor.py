from pydantic import BaseModel


class sensor_data(BaseModel):
    id: int
    name: str
    value: float
    timestamp: str
