"""Create reproducible synthetic starter CSV files for local development only."""
from __future__ import annotations

import csv
import random
from datetime import date
from pathlib import Path

random.seed(42)
ROOT = Path(__file__).parent

WASTES = {
    "Rice Straw": (6.8, 1.35),
    "Wheat Straw": (5.9, 1.20),
    "Corn Husk": (7.2, 1.45),
    "Sugarcane Bagasse": (4.8, 1.05),
    "Cotton Stalk": (6.1, 1.30),
    "Mustard Residue": (5.5, 1.10),
    "Maize Stalk": (6.4, 1.25),
}
STATES = ["Punjab", "Haryana", "Uttar Pradesh", "Rajasthan", "Madhya Pradesh"]
PRODUCTS = ["Biomass", "Compost", "Biochar"]


def make_profit_data() -> None:
    path = ROOT / "profit_training.csv"
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["waste_type", "quantity_kg", "state", "demand_index", "profit"])
        writer.writeheader()
        for waste_type, (base_price, base_cost) in WASTES.items():
            for state_index, state in enumerate(STATES):
                for _ in range(24):
                    quantity = random.randrange(100, 5001, 25)
                    demand = random.randint(55, 98)
                    price = base_price * (0.90 + demand / 1000) * (0.96 + state_index * 0.02)
                    cost = base_cost * (0.95 + random.random() * 0.12)
                    profit = round(quantity * (price - cost) + random.uniform(-350, 350), 2)
                    writer.writerow({"waste_type": waste_type, "quantity_kg": quantity, "state": state, "demand_index": demand, "profit": profit})


def make_demand_data() -> None:
    path = ROOT / "demand_history.csv"
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["date", "demand"])
        writer.writeheader()
        for month_number in range(72):
            year = 2020 + month_number // 12
            month = month_number % 12 + 1
            seasonal = [58, 61, 64, 68, 72, 76, 80, 84, 89, 93, 86, 70][month - 1]
            demand = round(seasonal + (year - 2020) * 1.8 + random.uniform(-4, 4), 2)
            writer.writerow({"date": date(year, month, 1).isoformat(), "demand": demand})


if __name__ == "__main__":
    make_profit_data()
    make_demand_data()
    print("Created data/profit_training.csv (840 rows) and data/demand_history.csv (72 rows).")
