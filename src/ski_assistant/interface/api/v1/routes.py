from uuid import UUID

from fastapi import APIRouter, Depends, Query

from ski_assistant.application.route.use_cases import GetRoute, SearchRoutes
from ski_assistant.interface.api.dependencies import get_route, get_search_routes
from ski_assistant.interface.schemas.route import RouteResponse, RouteSearchResponse

router = APIRouter(prefix="/routes", tags=["routes"])


@router.get("", response_model=RouteSearchResponse)
async def search_routes(
    q: str = Query(..., min_length=2, description="Search query"),
    limit: int = Query(10, ge=1, le=50),
    use_case: SearchRoutes = Depends(get_search_routes),
) -> RouteSearchResponse:
    results = await use_case.execute(query=q, limit=limit)
    return RouteSearchResponse(
        results=[RouteResponse.model_validate(r, from_attributes=True) for r in results],
        total=len(results),
    )


@router.get("/{route_id}", response_model=RouteResponse)
async def get_route_by_id(
    route_id: UUID,
    use_case: GetRoute = Depends(get_route),
) -> RouteResponse:
    route = await use_case.execute(route_id)
    return RouteResponse.model_validate(route, from_attributes=True)
