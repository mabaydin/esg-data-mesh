from typing import List

from pydantic import BaseModel
from starlette.applications import Starlette
from starlette.responses import JSONResponse
from starlette.routing import Route


class EmissionsSummary(BaseModel):
    scope: str
    year: int
    total_tco2e: float
    units: str = "tCO2e"
    source: str


class EmissionsResponse(BaseModel):
    totals: List[EmissionsSummary]


def health_check(request):
    return JSONResponse({"status": "ok", "service": "esg-data-mesh-api"})


async def get_emissions(request):
    payload = {
        "totals": [
            {"scope": "Scope 1", "year": 2024, "total_tco2e": 1250.5, "source": "Fuel combustion"},
            {"scope": "Scope 2", "year": 2024, "total_tco2e": 980.2, "source": "Purchased electricity"},
            {"scope": "Scope 3", "year": 2024, "total_tco2e": 4200.8, "source": "Supply chain and travel"},
        ]
    }
    return JSONResponse(payload)


async def get_scope1(request):
    return JSONResponse({
        "scope": "Scope 1",
        "description": "Direct GHG emissions from owned or controlled sources.",
        "sample_metrics": [
            {"facility": "Plant A", "fuel_consumption_mwh": 1200, "emissions_tco2e": 450.0},
            {"facility": "Plant B", "fuel_consumption_mwh": 980, "emissions_tco2e": 320.5},
        ],
    })


async def get_scope2(request):
    return JSONResponse({
        "scope": "Scope 2",
        "description": "Indirect emissions from purchased electricity, heat, or steam.",
        "sample_metrics": [
            {"site": "Headquarters", "electricity_mwh": 900, "emissions_tco2e": 180.2},
            {"site": "Data Center", "electricity_mwh": 1500, "emissions_tco2e": 310.0},
        ],
    })


async def get_scope3(request):
    return JSONResponse({
        "scope": "Scope 3",
        "description": "Value-chain emissions across suppliers, logistics, and business travel.",
        "sample_metrics": [
            {"category": "Purchased goods", "emissions_tco2e": 1500.0},
            {"category": "Business travel", "emissions_tco2e": 420.6},
            {"category": "Logistics", "emissions_tco2e": 680.3},
        ],
    })


app = Starlette(
    debug=False,
    routes=[
        Route("/health", endpoint=health_check),
        Route("/emissions", endpoint=get_emissions),
        Route("/emissions/scope1", endpoint=get_scope1),
        Route("/emissions/scope2", endpoint=get_scope2),
        Route("/emissions/scope3", endpoint=get_scope3),
    ],
)
