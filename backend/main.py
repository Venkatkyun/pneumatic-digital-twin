
import asyncio

from contextlib import asynccontextmanager
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.staticfiles import StaticFiles

from backend.simulation_manager import SimulationManager

from pydantic import BaseModel, Field

class PressureDropRequest(BaseModel):
    pressure_mpa: float = Field(gt=0, le=0.5)

simulation = SimulationManager()


async def simulation_loop():
    """Advance the simulation independently of WebSocket clients."""

    while True:

        if simulation.running:
            simulation.step()

        await asyncio.sleep(simulation.dt)


@asynccontextmanager
async def lifespan(app: FastAPI):

    task = asyncio.create_task(simulation_loop())

    yield

    task.cancel()

    try:
        await task
    except asyncio.CancelledError:
        pass


app = FastAPI(
    title="SMC Pneumatic Digital Twin API",
    description="Backend API for pneumatic machine simulation",
    version="1.0.0",
    lifespan=lifespan
)


# Serve the Three.js frontend
app.mount(
    "/visualization",
    StaticFiles(directory="visualization"),
    name="visualization"
)


@app.get("/")
def home():
    return {
        "message": "SMC Pneumatic Digital Twin API",
        "status": "running"
    }


@app.get("/api/state")
def get_state():
    return simulation.get_state()


@app.post("/api/simulation/start")
def start_simulation():
    simulation.start()

    return {
        "message": "Simulation started",
        "state": simulation.get_state()
    }


@app.post("/api/simulation/stop")
def stop_simulation():
    simulation.stop()

    return {
        "message": "Simulation paused",
        "state": simulation.get_state()
    }


@app.post("/api/faults/pressure-drop")
def apply_pressure_drop(request: PressureDropRequest):
    simulation.machine.fault_manager.apply_pressure_drop(
        request.pressure_mpa
    )

    return {
        "message": "Pressure drop fault activated",
        "faults": simulation.machine.fault_manager.get_state(),
        "state": simulation.get_state()
    }

class AirLeakageRequest(BaseModel):
    leakage_rate: float = Field(ge=0, le=0.1)

@app.post("/api/faults/air-leakage")
def apply_air_leakage(request: AirLeakageRequest):
    simulation.machine.fault_manager.apply_air_leakage(
        request.leakage_rate
    )

    return {
        "message": "Air leakage fault activated",
        "faults": simulation.machine.fault_manager.get_state(),
        "state": simulation.get_state()
    }


@app.post("/api/faults/air-leakage/clear")
def clear_air_leakage():
    simulation.machine.fault_manager.clear_air_leakage()

    return {
        "message": "Air leakage fault cleared",
        "faults": simulation.machine.fault_manager.get_state(),
        "state": simulation.get_state()
    }

@app.post("/api/faults/clear")
def clear_faults():
    simulation.machine.fault_manager.clear_pressure_drop()

    return {
        "message": "Pressure drop fault cleared",
        "faults": simulation.machine.fault_manager.get_state(),
        "state": simulation.get_state()
    }

@app.post("/api/simulation/reset")
def reset_simulation():
    simulation.reset()

    return {
        "message": "Simulation reset",
        "state": simulation.get_state()
    }


@app.websocket("/ws/state")
async def stream_state(websocket: WebSocket):

    await websocket.accept()

    try:
        while True:

            await websocket.send_json(
                simulation.get_state()
            )

            await asyncio.sleep(0.05)

    except WebSocketDisconnect:
        pass

class ActuatorSlowdownRequest(BaseModel):
    axis: str = Field(default="both", pattern="^(x|z|both)$")
    slowdown_factor: float = Field(gt=0, le=1)

@app.post("/api/faults/actuator-slowdown")
def apply_actuator_slowdown(request: ActuatorSlowdownRequest):
    simulation.machine.fault_manager.apply_actuator_slowdown(
        axis=request.axis,
        slowdown_factor=request.slowdown_factor
    )

    return {
        "message": "Actuator slowdown fault activated",
        "faults": simulation.machine.fault_manager.get_state(),
        "state": simulation.get_state()
    }


@app.post("/api/faults/actuator-slowdown/clear")
def clear_actuator_slowdown():
    simulation.machine.fault_manager.clear_actuator_slowdown()

    return {
        "message": "Actuator slowdown fault cleared",
        "faults": simulation.machine.fault_manager.get_state(),
        "state": simulation.get_state()
    }