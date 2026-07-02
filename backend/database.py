import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "data" / "agriwaste.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS farmers(id INTEGER PRIMARY KEY, name TEXT, phone TEXT UNIQUE, state TEXT, language TEXT DEFAULT 'en', category TEXT);
CREATE TABLE IF NOT EXISTS waste_types(id INTEGER PRIMARY KEY, name TEXT UNIQUE, co2_factor REAL, base_rate REAL);
CREATE TABLE IF NOT EXISTS products(id INTEGER PRIMARY KEY, waste_type TEXT, name TEXT, investment REAL, monthly_profit REAL, risk TEXT, demand INTEGER, roi INTEGER);
CREATE TABLE IF NOT EXISTS buyers(id INTEGER PRIMARY KEY, name TEXT, industry TEXT, location TEXT, state TEXT, phone TEXT, price_per_kg REAL, distance_km REAL, rating REAL, verified INTEGER DEFAULT 1);
CREATE TABLE IF NOT EXISTS profit_rates(id INTEGER PRIMARY KEY, waste_type TEXT, state TEXT, rate_per_kg REAL, processing_cost REAL);
CREATE TABLE IF NOT EXISTS government_schemes(id INTEGER PRIMARY KEY, name TEXT, description TEXT, state TEXT, category TEXT, benefit TEXT, url TEXT);
CREATE TABLE IF NOT EXISTS demand_forecasts(id INTEGER PRIMARY KEY, product TEXT, period TEXT, demand_index INTEGER, growth REAL);
"""

WASTES = [('Rice Straw',1.46,6.8),('Wheat Straw',1.38,5.9),('Corn Husk',1.21,7.2),('Sugarcane Bagasse',1.08,4.8),('Cotton Stalk',1.32,6.1),('Mustard Residue',1.29,5.5),('Maize Stalk',1.24,6.4)]
BUYERS = [('GreenFuel Punjab','Biomass energy','Ludhiana','Punjab','+919876543210',8.5,12.4,4.8),('Dharti Organics','Organic compost','Patiala','Punjab','+919811223344',7.8,18.7,4.6),('EcoBoard Industries','Packaging & board','Jalandhar','Punjab','+919922334455',9.2,31.2,4.9),('Kisan Mushroom Co.','Mushroom farming','Ambala','Haryana','+919744556677',10.1,43.5,4.7)]
SCHEMES = [('Crop Residue Management Scheme','Financial assistance for in-situ crop residue machinery.','All','All','Up to 50% subsidy','https://agrimachinery.nic.in'),('Agriculture Infrastructure Fund','Affordable financing for post-harvest infrastructure.','All','All','3% interest subvention','https://agriinfra.dac.gov.in'),('PMEGP','Credit-linked subsidy for new rural micro-enterprises.','All','Small/Marginal','15–35% margin money subsidy','https://www.kviconline.gov.in')]

def connect():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with connect() as db:
        db.executescript(SCHEMA)
        db.executemany('INSERT OR IGNORE INTO waste_types(name,co2_factor,base_rate) VALUES(?,?,?)', WASTES)
        if not db.execute('SELECT 1 FROM buyers LIMIT 1').fetchone():
            db.executemany('INSERT INTO buyers(name,industry,location,state,phone,price_per_kg,distance_km,rating) VALUES(?,?,?,?,?,?,?,?)', BUYERS)
        if not db.execute('SELECT 1 FROM government_schemes LIMIT 1').fetchone():
            db.executemany('INSERT INTO government_schemes(name,description,state,category,benefit,url) VALUES(?,?,?,?,?,?)', SCHEMES)

def rows(query, params=()):
    with connect() as db:
        return [dict(x) for x in db.execute(query, params).fetchall()]
