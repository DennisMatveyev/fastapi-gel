from uuid import UUID
from gel import create_async_client, AsyncIOClient

from src.api.pydantic_schema import (
    Card as CardSchema, 
    CardCreate as CardCreateSchema, 
    Deck as DeckSchema, 
    DeckBase as DeckBaseSchema
)
from .models import Card, Deck


db_client = create_async_client()


class Repository:
    """
    Gel codegen tool gnerated models and query builder repository.
    DOES NOT WORK !!!!!
    Docs are absent, raw tool, there are broken things.
    Need wait for readiness.
    """
    def __init__(self, db: AsyncIOClient):
        self._db = db
    
    async def add_card_to_deck(self, deck_id: UUID, card: CardCreateSchema) -> Card | None:
        deck_query = Deck.select(
            lambda d: {
                "max_order": d.cards.order.max()
            }
        ).filter(lambda d: d.id == deck_id)
        
        deck_result = await self._db.query_single(deck_query)
        next_order = (deck_result.max_order or -1) + 1
        
        card_insert = Card.insert(
            front=card.front, back=card.back, order=next_order
        )
        update_deck = Deck.update(
            lambda d: d.id == deck_id, cards__append=card_insert
        )
        await self._db.execute(update_deck)
        
        card_query = card_insert.select(
            lambda c: {
                "id": c.id,
                "front": c.front,
                "back": c.back,
            }
        )
        return await self._db.query_single(card_query)

    async def update_deck(self, deck_id: UUID, deck_update: DeckBaseSchema) -> Deck | None:
        update_data = {}
        
        if deck_update.name is not None:
            update_data["name"] = deck_update.name
        
        if deck_update.description is not None:
            update_data["description"] = deck_update.description
        
        query = Deck.update(
            lambda d: d.id == deck_id, **update_data
        ).select(
            lambda d: {
                "id": d.id,
                "name": d.name,
                "description": d.description,
                "cards": d.cards.select(
                    lambda c: {
                        "id": c.id,
                        "front": c.front,
                        "back": c.back,
                    }
                )
            }
        )
        return await self._db.query_single(query)
    
    async def create_deck(self, deck: DeckBaseSchema) -> Deck:
        card_inserts = [
            Card(front=card.front, back=card.back, order=i)
            for i, card in enumerate(deck.cards)
        ]
        deck_insert = Deck(
            name=deck.name, description=deck.description, cards=card_inserts
        )
        deck = await self._db.sync(deck_insert)
        
        return deck
    
    async def fetch_deck_by_id(self, deck_id: UUID) -> Deck | None:
        query = Deck.select(
            lambda d: {
                "id": d.id,
                "name": d.name,
                "description": d.description,
                "cards": d.cards.select(
                    lambda c: {
                        "id": c.id,
                        "front": c.front,
                        "back": c.back,
                    }
                ).order_by(lambda c: c.order)
            }
        ).filter(lambda d: d.id == deck_id)
        
        return await self._db.query_single(query)
    
    async def fetch_all_decks(self) -> list[DeckSchema]:
        query = Deck.select(lambda d: {"id": d.id, "name": d.name})
            
        return await self._db.query(query)

    async def delete_card(self, card_id: UUID) -> bool:
        query = Card.delete(lambda c: c.id == card_id)
        result = await self._db.execute(query)
        return result is not None


def get_repository() -> Repository:
    return Repository(db_client)
