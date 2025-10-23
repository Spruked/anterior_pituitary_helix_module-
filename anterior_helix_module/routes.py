"""
FastAPI routes for the Anterior Helix Module.
Provides REST endpoints for reasoning and decision-making.
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, Optional
from .anterior_pituitary_helix import AnteriorPituitaryHelix
from .vault_loader import VaultLoader
from .harmonizer_cb import HarmonizerCallback

app = FastAPI(title="Anterior Helix API", version="1.0.0")

# Global helix instance
helix: Optional[AnteriorPituitaryHelix] = None

class ReasoningRequest(BaseModel):
    inputs: Dict[str, Any]
    include_principles: bool = True
    include_violations: bool = True

class ActionRegistration(BaseModel):
    action_name: str
    condition: Optional[str] = None  # Python expression as string
    pleasure_weight: float = 1.0
    pain_weight: float = 1.0
    gladwell_priority: float = 0.5
    a_priori_constraints: list = []

@app.on_event("startup")
async def startup_event():
    """Initialize the helix on startup."""
    global helix
    vault_loader = VaultLoader()
    harmonizer = HarmonizerCallback()

    helix = AnteriorPituitaryHelix(
        harmonizer_cb=harmonizer,
        reflection_vault_path=vault_loader.config["reflection_vault_path"]
    )

    # Load vaults
    reflection_vault = vault_loader.load_reflection_vault()
    # Integrate vaults into helix if needed

@app.post("/reason")
async def reason(request: ReasoningRequest):
    """Execute reasoning with given inputs."""
    if not helix:
        raise HTTPException(status_code=500, detail="Helix not initialized")

    try:
        result = helix.execute(request.inputs)

        # Filter response based on request
        response = result["exports"]["canonical"]["a_priori"]
        if not request.include_principles:
            response.pop("principles", None)
        if not request.include_violations:
            response.pop("violations", None)

        return {"result": response}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/register_action")
async def register_action(registration: ActionRegistration):
    """Register a new action in the helix."""
    if not helix:
        raise HTTPException(status_code=500, detail="Helix not initialized")

    try:
        # Convert string condition to callable
        condition = None
        if registration.condition:
            # Note: In production, use safe evaluation
            condition = eval(f"lambda inputs: {registration.condition}")

        # For demo, we'll use a placeholder action
        def placeholder_action(inputs):
            return f"Executed {registration.action_name}"

        helix.add_main_logic(
            placeholder_action,
            condition=condition,
            pleasure_weight=registration.pleasure_weight,
            pain_weight=registration.pain_weight,
            gladwell_priority=registration.gladwell_priority,
            a_priori_constraints=registration.a_priori_constraints
        )

        return {"message": f"Action {registration.action_name} registered successfully"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/status")
async def get_status():
    """Get helix status and memory info."""
    if not helix:
        raise HTTPException(status_code=500, detail="Helix not initialized")

    return {
        "status": "active",
        "epigenetic_memory_count": len(helix.epigenetic_memory),
        "helix_main_count": len(helix.helix_main),
        "noumenal_drift_length": len(helix.noumenal_drift)
    }

@app.get("/vaults")
async def get_vaults():
    """Get loaded vault information."""
    vault_loader = VaultLoader()
    return {
        "reflection_vault": vault_loader.load_reflection_vault(),
        "seed_vault": vault_loader.load_seed_vault(),
        "a_priori_vault": vault_loader.load_a_priori_vault(),
        "a_posteriori_vault": vault_loader.load_a_posteriori_vault()
    }