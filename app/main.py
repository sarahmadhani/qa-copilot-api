from fastapi import FastAPI
from scalar_fastapi import get_scalar_api_reference
from fastapi.responses import HTMLResponse

from app.router import router

app = FastAPI(
    title="QA Copilot API",
    description="AI-powered QA testcase generator",
    version="1.0.0",
    docs_url=None,
    redoc_url=None
)

# Register routes
app.include_router(router)

# Scalar Docs
@app.get("/scalar", include_in_schema=False)
async def scalar_html() -> HTMLResponse:
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title="QA Copilot API"
    )