# app/infrastructure/api/schemas/token.py
# Esquemas Pydantic para tokens de autenticación.

from pydantic import BaseModel
from typing import Optional

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None
