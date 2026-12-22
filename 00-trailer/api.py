from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Network inventory")


class Device(BaseModel):
    """One device on the network."""

    name: str
    address: str
    online: bool = True


devices: dict[str, Device] = {}


@app.post("/devices", status_code=201)
async def add_device(device: Device) -> Device:
    """Save a new device."""
    if device.name in devices:
        raise HTTPException(409, "Device already exists")
    devices[device.name] = device
    return device


@app.get("/devices/{name}")
async def get_device(name: str) -> Device:
    """Find one device by its name."""
    if name not in devices:
        raise HTTPException(404, "Device not found")
    return devices[name]


@app.get("/health")
async def health() -> dict[str, int]:
    """Count the devices that are online."""
    online = sum(d.online for d in devices.values())
    return {"online": online, "total": len(devices)}
