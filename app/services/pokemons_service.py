import httpx
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.pokemons import Pokemons
from app.schemas.pokemons import PokemonsCreate, PokemonsResponse
from app.repositories.pokemons_repositorys import get_pokemon_by_name, list_pokemons, get_pokemon_by_id, delete_pokemon

async def criar_pokemon_da_api(db: Session, nome_pokemon: str):

    nome_clean = nome_pokemon.lower().strip()
    if get_pokemon_by_name(db, nome_clean):
        raise HTTPException(status_code=400, detail="Pokémon já cadastrado")

    async with httpx.AsyncClient() as client:
        response = await client.get(f"https://pokeapi.co/api/v2/pokemon/{nome_clean}")

    if response.status_code == 404:
        raise HTTPException(status_code=404, detail="Pokémon não encontrado na PokeAPI")

    if response.status_code != 200:
        raise HTTPException(status_code=502, detail="Erro ao comunicar com PokeAPI")

    data = response.json()

    habilidades_lista = [item['ability']['name'] for item in data.get('abilities', [])]

    sprites = data.get('sprites', {})
    imagem_url = sprites.get('front_default')

    som_url = data.get('cries', {}).get('latest') if 'cries' in data else None

    db_pokemon = Pokemons(
        nome=data['name'],
        tipo=data['types'][0]['type']['name'] if data.get('types') else 'unknown',
        habilidades=habilidades_lista,
        imagens=[imagem_url] if imagem_url else [],
        som=som_url
    )

    db.add(db_pokemon)
    db.commit()
    db.refresh(db_pokemon)

    return db_pokemon


async def buscar_pokemon_da_api(nome: str):
    async with httpx.AsyncClient() as client:
        response = await client.get(f"https://pokeapi.co/api/v2/pokemon/{nome}")
    if response.status_code == 404:
        raise HTTPException(status_code=404, detail="Pokémon não encontrado na PokeAPI")
    if response.status_code != 200:
        raise HTTPException(status_code=502, detail="Erro ao comunicar com PokeAPI")
    return response.json()

def listar_pokemons(db: Session):
    return list_pokemons(db)

def buscar_pokemon_por_nome(db: Session, nome: str):
    return get_pokemon_by_name(db, nome)

def buscar_pokemon_por_id(db: Session, id: int):
    return get_pokemon_by_id(db, id)

def deletar_pokemon(db: Session, id: int):
    return delete_pokemon(db, id)
