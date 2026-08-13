# Day 3 — FastAPI Order Book Service

## Built

- FastAPI application
- POST /orders
- DELETE /orders/{order_id}
- GET /orderbook
- GET /health
- Pydantic request validation
- API integration tests

## Architecture

HTTP request
→ FastAPI
→ Pydantic
→ API endpoint
→ Domain Order
→ OrderBook
→ Matching engine
→ JSON response

## Key Concepts Learned

### API validation

Pydantic validates the incoming request before it reaches
the OrderBook.

### API/domain separation

SideEnum belongs to the API layer while Side belongs to
the domain layer.

Conversion:

Side(request.side.value)

### Application state

The current implementation uses one in-memory OrderBook
shared by the FastAPI application.

### Decimal and JSON

Decimal values are converted to strings before being returned
by the API to preserve financial precision.

### HTTP errors

A failed cancellation is translated from the domain-level
False result into HTTP 404 Not Found.

## Testing

Model tests: 8 passed
OrderBook tests: 6 passed
API tests: 2 passed

Total: 16 passed, 0 failed.

## Manual Verification

Verified through Swagger UI:

- SELL order submission
- BUY order submission
- Matching through HTTP
- Empty order book after complete match
- Cancellation of nonexistent order → 404

## Known Issues / Future Cleanup

- Global in-memory OrderBook causes test state sharing.
- datetime.utcnow() deprecation warning.
- Starlette/httpx TestClient compatibility warning.
- In-memory state will eventually be replaced with persistence.

## Reflection

Got stuck on:

[write honestly]

Could I explain the HTTP → Pydantic → API → OrderBook → JSON
flow cold?

[yes/no]

What clicked today:

[write in your own words]