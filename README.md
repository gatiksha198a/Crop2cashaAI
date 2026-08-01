# AgriWaste → Profit AI

An offline-first, multilingual platform that helps Indian farmers identify crop residue, estimate profit, discover conversion businesses, find verified buyers, and access government support instead of burning agricultural waste.

## Product highlights

- Camera-first AI scanner with a MobileNetV2/TFLite training pipeline
- Quantity-aware profit intelligence and 6-month demand forecast
- Swipeable waste-to-business ideas with investment, ROI, risk, and demand
- Visual waste → processing → product → market → profit roadmap
- Carbon impact translated into trees and pollution reduction
- Map-style marketplace with call, WhatsApp, and navigation actions
- English, Hindi, and Punjabi UI, voice entry, read-aloud affordances
- Installable PWA with network-first cache fallback and local demo inference
- FastAPI, validated payloads, SQLite seed data, and automatic OpenAPI docs
- Responsive Power BI-style analytics using Recharts

## Architecture

```text
React + TypeScript + Tailwind/Vite PWA
              │ /api
        FastAPI service
        ├── SQLite repository
        ├── TFLite classifier boundary
        ├── profit model boundary
        ├── forecast service
        └── multilingual RAG boundary
```

The included application works immediately with deterministic local recommendations. The `ml/` pipelines are the upgrade path for trained artifacts; production inference can replace the clearly marked boundary in `backend/main.py` without changing the frontend contracts.

## Run locally

Prerequisites: Node 20+, Python 3.11+.

```bash
npm install
npm run dev
```

In a second terminal:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r backend/requirements.txt
uvicorn backend.main:app --reload
```

Open `http://localhost:5173`. API documentation is at `http://localhost:8000/docs`.

### Backend speech

The FastAPI backend includes speech routes:

- `POST /api/speech/transcribe`: upload mono 16-bit PCM WAV audio and receive text plus a Crop2Cash intent.
- `POST /api/speech/intent`: send text and receive the matching app intent/route.
- `POST /api/speech/speak`: send text and receive a WAV read-aloud response.

Speech-to-text uses local Vosk models for offline operation. Place model folders in `backend/models/`, for example `backend/models/vosk-model-small-en-us-0.15` for English and `backend/models/vosk-model-small-hi-0.22` for Hindi. Text-to-speech uses the local OS voice through `pyttsx3`; Hindi and Punjabi output depends on voices installed on the machine.

## Production deployment

Frontend on Vercel: import the repository, use `npm run build`, output `dist`, and set `VITE_API_URL` if the API is on another origin. The included rewrite supports SPA routes.

Backend on Render: create from `render.yaml`. For multiple instances, migrate SQLite to PostgreSQL and put the connection URL in an environment secret. Restrict CORS to the deployed frontend domain. Persist models in object storage or bake versioned artifacts into the image.

The root `Dockerfile` builds both layers. In a unified deployment, add FastAPI static-file mounting for `dist`; split hosting is recommended for CDN performance.

## ML training

- `ml/train_classifier.py`: class-folder image data → MobileNetV2 → SavedModel + TFLite
- `ml/train_profit.py`: validates Random Forest and Gradient Boosting, persists the lowest-MAE pipeline
- `ml/forecast_demand.py`: Prophet monthly demand forecast

Model accuracy is data-dependent. Do not claim 90%+ until a held-out, farmer-field dataset confirms it. Track per-class precision/recall, state-wise error, and seasonal drift.

## Production checklist

- Replace demo inference with signed, versioned model artifacts
- Add phone OTP, consent, role-based admin access, and audit logs
- Use PostgreSQL/PostGIS for concurrent marketplace geospatial queries
- Encrypt farmer PII, validate buyer records, and rotate secrets
- Cache district data and Vosk language packs after explicit user opt-in
- Add Sentry/OpenTelemetry, rate limiting, backups, and model monitoring
- Complete usability testing with low-literacy farmers in all three languages

## Database schema

SQLite initializes automatically at `backend/data/agriwaste.db` with tables: `farmers`, `waste_types`, `products`, `buyers`, `profit_rates`, `government_schemes`, and `demand_forecasts`. Schema and seed data live in `backend/database.py`.

## Resume description

Built an offline-first AI agri-circular-economy platform using React, TypeScript, Tailwind CSS, FastAPI, SQLite, MobileNetV2/TFLite, and demand forecasting. Designed multilingual voice-led workflows for crop-waste detection, profit prediction, carbon impact, government schemes, and verified buyer discovery, with an installable PWA and responsive analytics dashboard.

## Research paper abstract

Crop-residue burning causes severe seasonal air pollution while discarding material with measurable economic value. We present AgriWaste → Profit AI, a multilingual, offline-first decision-support platform that links on-device residue classification with regional profit estimation, product recommendations, demand forecasting, carbon accounting, and buyer discovery. The interaction model prioritizes camera, voice, icons, and low-bandwidth operation for rural Indian users. A modular architecture combines MobileNetV2/TFLite classification, ensemble regression, time-series forecasting, retrieval-assisted guidance, and a geospatial marketplace behind stable API boundaries. The proposed evaluation measures classifier performance, profit-estimation error, recommendation relevance, task completion among low-literacy users, latency on low-end devices, and avoided CO₂-equivalent emissions. The system reframes residue management from compliance cost to accessible rural enterprise creation.

## Presentation outline

1. The ₹ opportunity hidden in crop residue
2. Farmer pain: unknown products, prices, buyers, and schemes
3. Solution: scan → understand → convert → sell → measure impact
4. Live demo: rice straw to mushroom business plan
5. AI stack and offline-first architecture
6. Farmer-first multilingual voice UX
7. Profit engine, buyer marketplace, and carbon accounting
8. Responsible AI, validation, and field evaluation
9. Business model: buyer leads, enterprise plans, institutional analytics
10. Roadmap: district pilots, verified partners, national scale

## License

Prototype source provided for project use. Validate regulatory, financial, scheme, and market information before real-world recommendations.
