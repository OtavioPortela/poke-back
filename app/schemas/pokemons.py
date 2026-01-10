from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class PokemonsBase(BaseModel):
    nome: str
    tipo: str
    habilidades: list[str]
    imagens: list[str]
    som: Optional[str] = None


class PokemonsCreate(PokemonsBase):
    nome: str

class PokemonsCreateRequest(BaseModel):
    nome: str

class PokemonsResponse(PokemonsBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True
