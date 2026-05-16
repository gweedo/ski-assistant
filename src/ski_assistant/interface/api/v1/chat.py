from fastapi import APIRouter, Depends

from ski_assistant.application.chat.use_cases import ProcessChatMessage
from ski_assistant.interface.api.dependencies import get_process_chat
from ski_assistant.interface.schemas.chat import ChatRequest, ChatResponse

router = APIRouter(prefix="/chat", tags=["chat"])


@router.post("", response_model=ChatResponse)
async def chat(
    body: ChatRequest,
    use_case: ProcessChatMessage = Depends(get_process_chat),
) -> ChatResponse:
    history = [{"role": m.role, "content": m.content} for m in body.history]
    reply = await use_case.execute(message=body.message, history=history)
    return ChatResponse(reply=reply)
