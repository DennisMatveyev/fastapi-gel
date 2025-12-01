import uuid
from fastapi import APIRouter, Depends, HTTPException

from src.db.repository import Repository, get_repository
from .pydantic_schema import Card, CardCreate, Deck, DeckBase, DeckCreate


router = APIRouter(prefix="/decks", tags=["decks"])


@router.get("/", response_model=list[Deck], status_code=200)
async def get_decks(db: Repository = Depends(get_repository)):
    return await db.fetch_all_decks()


@router.get("/{deck_id}", response_model=Deck, status_code=200)
async def get_deck(deck_id: uuid.UUID, db: Repository = Depends(get_repository)):
    deck = await db.fetch_deck_by_id(deck_id)

    if not deck:
        raise HTTPException(status_code=404, detail=f"Deck with id {deck_id} not found")

    return deck


@router.post("/create", response_model=Deck, status_code=201)
async def create_deck(deck: DeckCreate, db: Repository = Depends(get_repository)):
    return await db.create_deck(deck)


@router.put("/{deck_id}", response_model=Deck, status_code=200)
async def update_deck(deck_id: uuid.UUID, deck_update: DeckBase, db: Repository = Depends(get_repository)):
    updated_deck = await db.update_deck(deck_id, deck_update)

    if not updated_deck:
        raise HTTPException(status_code=404, detail="Deck not found")

    return updated_deck


@router.post("/{deck_id}/cards", response_model=Card, status_code=201)
async def add_card(deck_id: uuid.UUID, card: CardCreate, db: Repository = Depends(get_repository)):
    new_card = await db.add_card_to_deck(deck_id, card)

    if not new_card:
        raise HTTPException(status_code=400, detail="Card could not be added to deck")

    return new_card


@router.delete("/cards/{card_id}", status_code=204)
async def delete_card(card_id: uuid.UUID, db: Repository = Depends(get_repository)):
    deleted = await db.delete_card(card_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Card not found")

    return {"message": "Card deleted"}
