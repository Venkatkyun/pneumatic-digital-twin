# SMC-Inspired Pneumatic Machine Digital Twin

A software-based digital twin prototype of a two-axis pneumatic pick-and-place machine, featuring 3D visualization, real-time simulation, pneumatic monitoring, and fault injection.

## 1. Project Overview

This project simulates the operation of a pneumatic pick-and-place machine using Python and visualizes its behavior through an interactive 3D interface.

The system models two pneumatic cylinders (X and Z axes), a gripper, a pneumatic supply system, and an automatic pick-and-place sequence.

It also simulates selected operating faults, allowing users to observe how pressure drops, air leakage, and actuator slowdown affect machine behavior.

**Project objectives:**
- Develop a simplified pneumatic machine simulation.
- Visualize machine movement in a 3D environment.
- Monitor actuator positions and pneumatic parameters in real time.
- Simulate operating faults and observe their effects.
- Build a modular foundation for future intelligent control experiments.

*This is an independent, SMC-inspired educational project and is not an official SMC product or validated industrial digital twin.*

## 2. System Architecture

The project follows a modular architecture in which Python is responsible for simulation logic, FastAPI handles communication, and Three.js provides visualization.

```text
                 USER INTERFACE
                       |
                Three.js Frontend
                       |
                 WebSocket / HTTP
                       |
                  FastAPI Backend
                       |
               Simulation Manager
                       |
              Python Simulation Core
                       |
          +------------+------------+
          |            |            |
       Cylinders    Pneumatic    Controller
                     System
          |            |            |
          +------------+------------+
                       |
                  Fault Manager
                       |
                 Machine State
                       |
              Real-time State Updates
                       |
                 Three.js View
```

**Architecture principle:** The Python simulation core is the source of truth. Three.js visualizes the state received from the backend and does not independently calculate machine physics.

## 3. Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| Backend | FastAPI |
| Real-time communication | WebSockets |
| 3D visualization | Three.js |
| Frontend | HTML, CSS, JavaScript |
| API validation | Pydantic |
| Testing | Pytest |
| API server | Uvicorn |

## 4. Machine Specifications

The simulated machine consists of two pneumatic linear actuators and a simplified pneumatic gripper.

### X-axis cylinder

| Parameter | Value |
|---|---:|
| Bore diameter | 25 mm |
| Rod diameter | 10 mm |
| Stroke length | 200 mm |
| Extension speed | 0.25 m/s |
| Retraction speed | 0.30 m/s |

### Z-axis cylinder

| Parameter | Value |
|---|---:|
| Bore diameter | 20 mm |
| Rod diameter | 8 mm |
| Stroke length | 100 mm |
| Extension speed | 0.20 m/s |
| Retraction speed | 0.25 m/s |

### Pneumatic system

| Parameter | Value |
|---|---:|
| Nominal supply pressure | 0.5 MPa |
| Gripper operation time | 0.3 seconds |

These parameters are configurable in the simulation implementation.

## 5. Simulation Features

### Automatic Pick-and-Place Operation

The machine executes an automatic sequence:

1. Home the machine.
2. Extend the X-axis.
3. Extend the Z-axis.
4. Close the gripper.
5. Retract the Z-axis.
6. Retract the X-axis.
7. Extend the Z-axis.
8. Open the gripper.
9. Retract the Z-axis.
10. Complete the cycle.

### 3D Machine Visualization

The Three.js interface displays:
- Horizontal X-axis movement.
- Vertical Z-axis movement.
- Gripper opening and closing.
- Workpiece movement.
- Live simulation time.

### Real-Time Monitoring

The monitoring dashboard displays:

- Supply pressure (MPa).
- X and Z actuator positions (mm).
- Actuator stroke progress.
- Current airflow (L/min).
- Total estimated air consumption (L).
- Current sequence operation.
- Sequence step and cycle status.
- Overall machine fault status.

### Interactive Simulation Controls

Users can operate the simulation directly through the browser:

- Start
- Pause
- Reset

### Fault Injection

Three fault scenarios are implemented.

**1. Pressure Drop**

Reduces the pneumatic supply pressure, affecting actuator movement speed and available force.

**2. Air Leakage**

Simulates pressure loss over time and additional estimated air consumption.

**3. Actuator Slowdown**

Reduces the extension and retraction speeds of selected actuators.

The dashboard identifies active faults and displays their status in real time.

## 6. Installation and Execution

### Prerequisites

- Python 3.10 or later.
- Git.
- Visual Studio Code (recommended).
- A modern web browser.
- Internet access for the Three.js CDN imports.

### Clone the repository

```bash
git clone https://github.com/Venkatkyun/pneumatic-digital-twin
cd smc-pneumatic-digital-twin
```

### Create a virtual environment

```powershell
python -m venv venv
```

Activate it:

```powershell
.\venv\Scripts\Activate.ps1
```

### Install dependencies

```powershell
pip install -r requirements.txt
```

### Start the backend

From the project root:

```powershell
uvicorn backend.main:app --reload
```

### Open the 3D visualization

Visit:

http://127.0.0.1:8000/visualization/machine_3d.html

The API documentation is available at:

http://127.0.0.1:8000/docs

## 7. API Endpoints

### Simulation control

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/state` | Retrieve current machine state |
| POST | `/api/simulation/start` | Start simulation |
| POST | `/api/simulation/stop` | Pause simulation |
| POST | `/api/simulation/reset` | Reset machine |

### Fault injection

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/faults/pressure-drop` | Apply pressure drop |
| POST | `/api/faults/clear` | Clear pressure drop |
| POST | `/api/faults/air-leakage` | Apply air leakage |
| POST | `/api/faults/air-leakage/clear` | Clear air leakage |
| POST | `/api/faults/actuator-slowdown` | Apply actuator slowdown |
| POST | `/api/faults/actuator-slowdown/clear` | Clear actuator slowdown |

### Real-time communication

| Protocol | Endpoint | Description |
|---|---|---|
| WebSocket | `/ws/state` | Stream live machine state |

## 8. Testing

The project uses Pytest for automated testing.

Run the test suite:

```powershell
python -m pytest tests/ -v
```

### Current test results

**29 tests passed**

Test coverage includes:

- Cylinder initialization and movement.
- Position limits and endpoint precision.
- Pressure-dependent actuator speed.
- Pneumatic force calculations.
- Air consumption and flow calculations.
- Pressure synchronization.
- Fault activation and clearing.
- Machine sequence execution.
- Complete pick-and-place cycle.

Normal operation, fault injection, and recovery have also been manually verified through the integrated application.

## 9. Simulation Assumptions and Limitations

This project uses simplified mathematical models to demonstrate pneumatic machine behavior.

Current limitations include:

- Pneumatic pressure and airflow are approximated.
- Air leakage uses a simplified pressure-loss model.
- Valve switching and chamber pressure dynamics are not physically modeled.
- Mechanical loads, friction, inertia, and collisions are not fully modeled.
- No connection to real pneumatic sensors, PLCs, or SMC hardware is implemented.
- The simulation has not been validated against experimental industrial measurements.

Therefore, the results demonstrate simulated behavior rather than validated real-world machine performance.

## 10. Future Scope

### Reinforcement Learning for Adaptive Control

A planned extension is to integrate reinforcement learning into the simulation.

Potential objectives:

- Develop a Gymnasium-compatible environment.
- Train a Proximal Policy Optimization (PPO) agent.
- Explore adaptive actuator control under changing operating conditions.
- Compare conventional sequence control with adaptive control.
- Evaluate performance under simulated faults.

A safety supervisor will remain responsible for enforcing machine operating limits.

## 11. Project Motivation

This project explores the intersection of mechanical automation, software engineering, simulation, and intelligent control.

It provides a foundation for understanding how digital representations of physical machines can support system monitoring, fault analysis, and future adaptive automation research.

---

**Project:** SMC-Inspired Pneumatic Machine Digital Twin  
**Category:** Industrial Automation | Simulation | Digital Twin  
**Status:** Phase 1 – Core simulation and interactive visualization implemented.