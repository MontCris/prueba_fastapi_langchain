from fastapi.routing import APIRouter
from app.db.model.sensor import sensor_data


router = APIRouter(prefix="/api/v1/metric", tags=["sensors"])



@router.get("/sensors")
async def read_sensors():
    list_of_sensors = []  # Aquí deberías implementar la lógica para obtener los sensores de la base de datos
    list_of_sensors.append(sensor_data(id=1, name="Sensor 1", value=23.5, timestamp="2024-06-01T12:00:00Z"))
    return {"message": "List of sensors", "sensors": list_of_sensors}

@router.post("/sensors")
async def create_sensor(sensor: sensor_data):
    return {"message": "Sensor created", "sensor": sensor}