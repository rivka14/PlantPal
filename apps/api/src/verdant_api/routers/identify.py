from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse

from verdant_api.auth import CurrentUser
from verdant_api.deps import mock_only
from verdant_api.mocks.identify_stream import mock_identify_stream
from verdant_api.schemas.identify import IdentifyRequest

router = APIRouter(prefix="/v1/identify", tags=["identify"], dependencies=[Depends(mock_only)])


@router.post(
    "",
    response_class=StreamingResponse,
    responses={
        200: {
            "content": {"text/event-stream": {}},
            "description": "SSE: step → result → care_plan_delta → done | error",
        }
    },
)
async def identify(body: IdentifyRequest, _: CurrentUser) -> StreamingResponse:
    return StreamingResponse(
        mock_identify_stream(body),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
    )
