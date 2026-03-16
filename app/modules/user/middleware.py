from fastapi import Header, HTTPException


async def require_api_key(x_api_key: str = Header(...)):
    """Dependency — aborts with 401 if X-API-KEY header is missing."""
    if not x_api_key:
        raise HTTPException(status_code=401, detail="X-API-KEY header is required")
