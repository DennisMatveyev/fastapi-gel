import uuid
from pydantic import BaseModel


class CardCreate(BaseModel):
    front: str
    back: str


class Card(CardCreate):
    id: uuid.UUID


class DeckBase(BaseModel):
    name: str
    description: str | None = None


class DeckCreate(DeckBase):
    cards: list[CardCreate]


class Deck(DeckBase):
    id: uuid.UUID
    cards: list[Card]