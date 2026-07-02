# Streamlit Community Cloud deployment

This repository now includes a Streamlit-ready demo entrypoint:

- `streamlit_app.py`
- `requirements.txt`

## Deploy steps

1. Push this folder to GitHub:

```text
https://github.com/gatiksha198a/Crop2cashaAI
```
2. Open https://share.streamlit.io/
3. Click **New app**.
4. Select repository `gatiksha198a/Crop2cashaAI` and branch `main`.
5. Set **Main file path** to:

```text
streamlit_app.py
```

6. Click **Deploy**.

Streamlit will install `requirements.txt` and generate a public live demo URL.

## Important note

The original React + FastAPI app remains the richer production architecture. Streamlit Community Cloud is best for a fast hackathon/demo link, so `streamlit_app.py` packages the core flows into a single deployable Python app: image upload/camera, waste detection, profit calculation, carbon impact, roadmap, marketplace, analytics, and chatbot-style guidance.
