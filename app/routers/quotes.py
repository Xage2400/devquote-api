from fastapi import APIRouter, HTTPException, Depends, Query
from typing import Optional, List
from app.models.quote import QuoteCreate, QuoteResponse, QuoteDB
from app.core.auth import get_current_user, require_admin
from app.core.database import get_table, QUOTES_TABLE
from boto3.dynamodb.conditions import Attr
import random

router = APIRouter(prefix="/quotes", tags=["Quotes"])


@router.get("/", response_model=List[QuoteResponse])
async def get_quotes(
    category: Optional[str] = Query(None, description="Filter by category"),
    limit: int = Query(20, ge=1, le=100),
):
    table = get_table(QUOTES_TABLE)

    if category:
        response = table.scan(FilterExpression=Attr("category").eq(category))
    else:
        response = table.scan()

    items = response.get("Items", [])
    # Sort by likes descending
    items.sort(key=lambda x: int(x.get("likes", 0)), reverse=True)
    return items[:limit]


@router.get("/random", response_model=QuoteResponse)
async def get_random_quote(category: Optional[str] = Query(None)):
    table = get_table(QUOTES_TABLE)

    if category:
        response = table.scan(FilterExpression=Attr("category").eq(category))
    else:
        response = table.scan()

    items = response.get("Items", [])
    if not items:
        raise HTTPException(status_code=404, detail="No quotes found")

    return random.choice(items)


@router.get("/{quote_id}", response_model=QuoteResponse)
async def get_quote(quote_id: str):
    table = get_table(QUOTES_TABLE)
    item = table.get_item(Key={"id": quote_id}).get("Item")
    if not item:
        raise HTTPException(status_code=404, detail="Quote not found")
    return item


@router.post("/", response_model=QuoteResponse, status_code=201)
async def create_quote(
    quote: QuoteCreate,
    current_user: dict = Depends(get_current_user),
):
    table = get_table(QUOTES_TABLE)
    quote_db = QuoteDB(
        **quote.model_dump(),
        submitted_by=current_user["username"],
    )
    table.put_item(Item=quote_db.model_dump())
    return quote_db.model_dump()


@router.put("/{quote_id}/like", response_model=QuoteResponse)
async def like_quote(quote_id: str):
    table = get_table(QUOTES_TABLE)
    item = table.get_item(Key={"id": quote_id}).get("Item")
    if not item:
        raise HTTPException(status_code=404, detail="Quote not found")

    response = table.update_item(
        Key={"id": quote_id},
        UpdateExpression="SET likes = likes + :inc",
        ExpressionAttributeValues={":inc": 1},
        ReturnValues="ALL_NEW",
    )
    return response["Attributes"]


@router.delete("/{quote_id}", status_code=204)
async def delete_quote(
    quote_id: str,
    admin: dict = Depends(require_admin),
):
    table = get_table(QUOTES_TABLE)
    item = table.get_item(Key={"id": quote_id}).get("Item")
    if not item:
        raise HTTPException(status_code=404, detail="Quote not found")
    table.delete_item(Key={"id": quote_id})
