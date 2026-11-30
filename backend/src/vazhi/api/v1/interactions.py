"""Submit a versioned conversational interaction."""

from fastapi import APIRouter

from vazhi.api.v1.schemas.session import InteractionBody, InteractionResponse, interaction_view
from vazhi.api.v1.session_http import Access, Services, SessionRoute, error_responses
from vazhi.session.public import MutationResult

router = APIRouter(tags=["Interactions"], route_class=SessionRoute)


@router.post(
    "/sessions/{session_id}/interactions",
    responses=error_responses(401, 404, 409, 413, 415, 422, 500, 503),
)
async def submit_interaction(
    body: InteractionBody, access: Access, services: Services
) -> InteractionResponse:
    def validate_projection(result: MutationResult) -> None:
        interaction_view(body.interaction_id, result)

    result = await services.interactions.submit(
        access.session_id,
        access.access_token,
        body.interaction_id,
        body.expected_state_version,
        body.input.to_domain(),
        validate_projection,
    )
    return interaction_view(body.interaction_id, result)
