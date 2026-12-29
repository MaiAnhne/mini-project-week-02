from __future__ import annotations

from pydantic import BaseModel, Field


class TokenResponse(BaseModel):  # Dữ liệu trả về sau khi đăng nhập thành công
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int = Field(..., description="Access token lifetime in seconds")


class AccessTokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int = Field(..., description="Access token lifetime in seconds")


class RefreshTokenRequest(BaseModel):  # Dữ liệu yêu cầu cấp lại mã truy cập
    refresh_token: str = Field(..., min_length=1)


class LogoutRequest(BaseModel):
    refresh_token: str | None = None
