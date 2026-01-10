from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_db
from app.schemas.pokemons import PokemonsResponse, PokemonsCreateRequest
from app.services.pokemons_service import criar_pokemon_da_api, listar_pokemons, buscar_pokemon_por_nome, buscar_pokemon_por_id, deletar_pokemon, buscar_pokemon_da_api

router = APIRouter(prefix="/pokemons", tags=["pokemons"])

@router.post("/", response_model=PokemonsResponse)
async def criar(pokemon: PokemonsCreateRequest, db: Session = Depends(get_db)):
    return await criar_pokemon_da_api(db, pokemon.nome)

@router.get("/", response_model=List[PokemonsResponse])
def listar(db: Session = Depends(get_db)):
    return listar_pokemons(db)

@router.get("/api/{nome}")
async def buscar_da_api(nome: str) -> dict:
    return await buscar_pokemon_da_api(nome)

@router.get("/nome/{nome}", response_model=PokemonsResponse)
def buscar_por_nome(nome: str, db: Session = Depends(get_db)):
    pokemon = buscar_pokemon_por_nome(db, nome)
    if not pokemon:
        raise HTTPException(status_code=404, detail="Pokémon não encontrado")
    return pokemon

@router.get("/{id}", response_model=PokemonsResponse)
def buscar_por_id(id: int, db: Session = Depends(get_db)):
    pokemon = buscar_pokemon_por_id(db, id)
    if not pokemon:
        raise HTTPException(status_code=404, detail="Pokémon não encontrado")
    return pokemon

@router.delete("/{id}")
def deletar(id: int, db: Session = Depends(get_db)):
    deletar_pokemon(db, id)
    return {"message": "Pokémon deletado com sucesso"}
