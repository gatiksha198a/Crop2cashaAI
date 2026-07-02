# API reference

Base URL: `/api`. Interactive OpenAPI documentation: `/docs`.

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Service and offline model status |
| POST | `/predict` | Multipart image classification (`file`) |
| POST | `/profit` | Profit and carbon estimate |
| GET | `/business-ideas?waste_type=Rice%20Straw` | Ranked conversion ideas |
| GET | `/buyers?state=Punjab` | Buyers ordered by distance |
| GET | `/schemes?state=Punjab&category=All` | Eligible support schemes |
| GET | `/forecast?product=Biomass` | Demand series and growth |
| POST | `/chatbot` | Multilingual farmer guidance |

Profit request:

```json
{"waste_type":"Rice Straw","quantity_kg":500,"state":"Punjab"}
```

Chat request:

```json
{"message":"How much can I earn?","language":"en"}
```

Errors follow FastAPI's standard `422` validation envelope. Add authentication, request IDs, pagination, and rate limiting before public deployment.
