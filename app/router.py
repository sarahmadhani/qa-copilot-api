from fastapi import APIRouter
from app.schema import (
    TestCaseRequest,
    TestCaseResponse,
    MetadataResponse
)
from app.services import generate_testcase_ai

import json
import time

router = APIRouter()

@router.post(
    "/generate-testcase",
    response_model=TestCaseResponse,
    tags=["AI QA"],
    summary="Generate AI Test Cases",
    description="Generate structured QA test cases using AI"
)
async def generate_testcase(req: TestCaseRequest):

    try:

        start_time = time.time()

        response, answer = generate_testcase_ai(
            message=req.message,
            guideline=req.guideline,
            temperature=req.temperature,
            max_tokens=req.max_tokens
        )

        duration = round(time.time() - start_time, 2)

        try:
            parsed_answer = json.loads(answer)
        except json.JSONDecodeError:
            parsed_answer = {
                "raw_response": answer
            }

        return TestCaseResponse(
            success=True,
            answer=parsed_answer,
            metadata=MetadataResponse(
                model=response.model,
                prompt_tokens=response.usage.prompt_tokens,
                completion_tokens=response.usage.completion_tokens,
                total_tokens=response.usage.total_tokens,
                duration_seconds=duration
            )
        )

    except Exception as e:

        return TestCaseResponse(
            success=False,
            error=str(e)
        )