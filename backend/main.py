from contextlib import asynccontextmanager
from typing import Literal
from pathlib import Path
from fastapi import BackgroundTasks, FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from .database import init_db, rows, WASTES
from .speech import detect_voice_intent, synthesize_speech, transcribe_upload

@asynccontextmanager
async def lifespan(_: FastAPI):
    init_db()
    yield

app = FastAPI(title='AgriWaste → Profit AI API', version='1.0.0', lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=['http://localhost:5173','http://127.0.0.1:5173'], allow_methods=['*'], allow_headers=['*'])

class ProfitRequest(BaseModel):
    waste_type: str = 'Rice Straw'
    quantity_kg: float = Field(500, gt=0, le=1000000)
    state: str = 'Punjab'

class ChatRequest(BaseModel):
    message: str
    language: Literal['en','hi','pa'] = 'en'

class SpeechTextRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=1000)
    language: Literal['en','hi','pa'] = 'en'

IDEAS = {
 'Rice Straw':[('Mushroom Farming',5000,12000,'Low',92,140),('Biochar Production',9000,18500,'Medium',87,106),('Eco Packaging',15000,28000,'Medium',95,87)],
 'Wheat Straw':[('Organic Compost',2500,8500,'Low',89,240),('Cattle Feed Blocks',7000,16500,'Low',91,136),('Biomass Pellets',12000,22000,'Medium',94,83)],
 'default':[('Organic Compost',2500,8500,'Low',89,240),('Biomass Fuel',7000,18000,'Medium',94,157),('Eco Board',14000,26000,'Medium',86,86)]
}

@app.get('/api/health')
def health(): return {'status':'healthy','offline_models':'ready'}

@app.post('/api/predict')
async def predict(file: UploadFile = File(...)):
    # Deterministic demo inference boundary; replace with TFLite interpreter in ml/inference.py.
    name = (file.filename or '').lower()
    waste = next((w[0] for w in WASTES if w[0].split()[0].lower() in name), 'Rice Straw')
    return {'waste_type':waste,'confidence':94.6,'alternatives':[{'name':'Wheat Straw','confidence':3.2},{'name':'Maize Stalk','confidence':2.2}]}

@app.post('/api/profit')
def profit(req: ProfitRequest):
    item = next((x for x in WASTES if x[0] == req.waste_type), WASTES[0])
    gross = req.quantity_kg * item[2]
    cost = req.quantity_kg * 1.35
    return {'waste_type':item[0],'quantity_kg':req.quantity_kg,'revenue':round(gross,2),'processing_cost':round(cost,2),'expected_profit':round(gross-cost,2),'profit_range':[round((gross-cost)*.88),round((gross-cost)*1.14)],'market_demand':92,'co2_saved_kg':round(req.quantity_kg*item[1],1)}

@app.get('/api/business-ideas')
def business_ideas(waste_type: str='Rice Straw'):
    values=IDEAS.get(waste_type,IDEAS['default'])
    return [{'name':a,'investment':b,'monthly_profit':c,'risk':d,'demand':e,'roi':f} for a,b,c,d,e,f in values]

@app.get('/api/buyers')
def buyers(state: str='Punjab'): return rows('SELECT * FROM buyers ORDER BY distance_km')

@app.get('/api/schemes')
def schemes(state: str='Punjab', category: str='All'): return rows('SELECT * FROM government_schemes')

@app.get('/api/forecast')
def forecast(product: str='Biomass'):
    return {'product':product,'series':[{'month':m,'demand':v} for m,v in zip(['Jan','Feb','Mar','Apr','May','Jun'],[62,68,65,76,82,91])],'next_month':91,'next_quarter':87,'annual_growth':18.4}

@app.post('/api/speech/transcribe')
async def speech_transcribe(file: UploadFile = File(...), language: Literal['en','hi','pa'] = 'en'):
    return await transcribe_upload(file, language)

@app.post('/api/speech/intent')
def speech_intent(req: SpeechTextRequest):
    return {'text':req.text,'language':req.language,**detect_voice_intent(req.text)}

@app.post('/api/speech/speak')
def speech_speak(req: SpeechTextRequest, background_tasks: BackgroundTasks):
    output_path = synthesize_speech(req.text, req.language)
    background_tasks.add_task(lambda path: Path(path).unlink(missing_ok=True), output_path)
    return FileResponse(output_path, media_type='audio/wav', filename='crop2cashai-voice.wav')

@app.post('/api/chatbot')
def chatbot(req: ChatRequest):
    text=req.message.lower()
    if 'scheme' in text or 'योजना' in text: answer='Crop Residue Management Scheme can cover up to 50% of eligible machinery costs.'
    elif 'buyer' in text or 'खरीदार' in text: answer='I found 4 verified buyers. GreenFuel Punjab is nearest at 12.4 km and offers ₹8.50/kg.'
    else: answer='For 500 kg rice straw, mushroom farming is a strong low-risk option. Estimated monthly profit is ₹12,000.'
    translations={'hi':'500 किलो धान की पराली से मशरूम उत्पादन अच्छा विकल्प है। अनुमानित मासिक लाभ ₹12,000 है।','pa':'500 ਕਿਲੋ ਝੋਨੇ ਦੀ ਪਰਾਲੀ ਲਈ ਖੁੰਬਾਂ ਦੀ ਕਾਸ਼ਤ ਵਧੀਆ ਵਿਕਲਪ ਹੈ। ਅਨੁਮਾਨਿਤ ਮਹੀਨਾਵਾਰ ਲਾਭ ₹12,000 ਹੈ।'}
    return {'answer':translations.get(req.language,answer),'sources':['ICAR crop residue guide','CRM Scheme guidelines'],'offline':True}
