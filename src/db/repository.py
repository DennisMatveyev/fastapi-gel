from uuid import UUID
from gel import create_async_client, AsyncIOClient

from src.api.pydantic_schema import Card, CardCreate, Deck, DeckBase


db_client = create_async_client()


class Repository:
    """EdgeQL queries repository"""
    def __init__(self, db: AsyncIOClient):
        self._db = db

    async def add_card_to_deck(self, deck_id: UUID, card: CardCreate) -> Card | None:
        return await self._db.query_single(
            """
            with
                deck := (select Deck filter .id = <uuid>$id),
                order := (max(deck.cards.order) + 1),
                new_card := (
                    insert Card {
                        front := <str>$front,
                        back := <str>$back,
                        order := order,
                    }
                ),
                updated := (
                    update deck
                    set {
                        cards += new_card
                    }
                ),
            select new_card { ** }
            """,
            id=deck_id,
            front=card.front,
            back=card.back,
        )
    
    async def update_deck(self, deck_id: UUID, deck_update: DeckBase) -> Deck | None:
        sets = []
        params = {"id": deck_id}

        if deck_update.name is not None:
            sets.append("name := <str>$name")
            params["name"] = deck_update.name

        if deck_update.description is not None:
            sets.append("description := <optional str>$description")
            params["description"] = deck_update.description

        return await self._db.query_single(
            f"""
            with updated := (
                update Deck
                filter .id = <uuid>$id
                set {{ {', '.join(sets)} }}
            )
            select updated {{ ** }}
            """, 
            **params
        )
    
    async def create_deck(self, deck: DeckBase) -> Deck:
        return await self._db.query_single(
            """
            select(
                with cards := <array<tuple<str, str, int64>>>$cards_data
                insert Deck {
                    name := <str>$name,
                    description := <optional str>$description,
                    cards := (
                        for card in array_unpack(cards)
                        insert Card {
                            front := card.0,
                            back := card.1,
                            order := card.2
                        }
                    )
                }
            ) { ** }
            """, 
            name=deck.name, 
            description=deck.description,
            cards_data=[(c.front, c.back, i) for i, c in enumerate(deck.cards)]
        )

    async def fetch_deck_by_id(self, deck_id: UUID) -> Deck | None:
        return await self._db.query_single(
            """
            select Deck {
                id,
                name,
                description,
                cards := (
                    select .cards {
                        id,
                        front,
                        back
                    }
                    order by .order
                )
            }
            filter .id = <uuid>$id
            """, 
            id=deck_id
        )

    async def fetch_all_decks(self) -> list[Deck]:
        return await self._db.query("""
            select Deck {
                id,
                name,
                description,
                cards := (
                    select .cards {
                        id,
                        front,
                        back
                    }
                    order by .order
                )
            }
            order by .updated_at desc                        
        """)
    
    async def delete_card(self, card_id: UUID) -> bool:
        return await self._db.query_single("""
            delete Card filter .id = <uuid>$card_id
        """, card_id=card_id)


def get_repository() -> Repository:
    return Repository(db_client)