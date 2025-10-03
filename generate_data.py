import random  
import pytz
import re
import csv # nanti kita hapus
from datetime import datetime, timedelta

# STUDY CASE RENTAL MOBIL
# NAMA  : ALFIAN FEBIYANTO
# CLASS : JCDEAH-006 

# setting timezone
local_tz = pytz.timezone("Asia/Jakarta")
created_at = datetime.now().astimezone(local_tz)
created_at_str = created_at.strftime("%Y-%m-%d %H:%M:%S")

# variabel list
FIRST_NAME = ["Budi","Siti","Purbaya","Eko","Wiliam","Johson","Joshua","Sarah","Andi","Kusuma"]
LAST_NAME  = ["Santoso","Saputra","Pratama","Lestari","Wibowo","Herlina","Wijaya","Putri","Hidayat","Kurniawan"]
ADDRESS_LIST = ["Ciputat","Ciputat Timur","Pamulang","Pondok Aren","Serpong","Serpong Utara","Setu"]
CARS_LIST = [
    ("Toyota", "Avanza"),
    ("Honda", "Brio"),
    ("Suzuki", "Ertiga"),
    ("Mitsubishi", "Xpander"),
    ("Toyota", "Fortuner"),
    ("Honda", "HR-V"),
    ("BMW", "M4"),
    ("Mazda", "CX-5"),
    ("Hyundai", "Creta"),
    ("Tesla", "Model-3"),
]
COLORS = ["Red","Black","Silver","White","Blue"]
PAY_METHODS = ["TUNAI", "TRANSFER", "GOPAY"]

# --- helper: ID generator ---
def generate_id(prefix, number):
    return f"{prefix}-{str(number).zfill(3)}"

# --- generate email ---
def generate_email(fn, ln):
    username = re.sub(r"[^a-z0-9]", "", (fn+ln).lower())
    return f"{username}@gmail.com"

# --- generate customers ---
def generate_customers(n=20):
    CUSTOMERS = []
    for i in range(1, n+1):
        fn = random.choice(FIRST_NAME)
        ln = random.choice(LAST_NAME)
        CUSTOMERS.append({
            "id": generate_id("CUS", i),
            "first_name": fn,
            "last_name": ln,
            "age": random.randint(25,40),
            "phone": f"08{random.randint(1000000000,9999999999)}",
            "address": random.choice(ADDRESS_LIST),
            "email": generate_email(fn, ln),
            "created_at": created_at_str
        })
    return CUSTOMERS

# --- generate cars ---
def generate_cars(n=10):
    CARS = []
    for i in range(1 ,n+1):
        brand, model =random.choice(CARS_LIST)
        CARS.append({
            "id": generate_id("CAR", i),
            "brand": brand,
            "model": model,
            "color": random.choice(COLORS),
            "year": random.randint(2022,2025),
            "created_at": created_at_str
        })
    return CARS

# --- generate rentals ---
def generate_rentals(CUSTOMERS, CARS):
    RENTALS = []
    for i, cust in enumerate(CUSTOMERS, start=1):
        car = random.choice(CARS)
        START_DATE = datetime.now().date()
        DAYS = random.randint(1,7)
        END_DATE = START_DATE + timedelta(days=DAYS)
        PRICE = random.choice([200_000,300_000,400_000,500_000])
        RENTALS.append({
            "id": generate_id("REN", i),
            "customer_id": cust["id"],
            "car_id": car["id"],
            "rental_start": str(START_DATE),
            "rental_end_plan": str(END_DATE),
            "days": DAYS,
            "price": PRICE,
            "created_at": created_at_str
        })
    return RENTALS

# --- generate payments ---
def generate_payments(RENTALS):
    PAYMENTS = []
    for i, rent in enumerate(RENTALS, start=1):
        PAYMENTS.append({
            "id": generate_id("PAY", i),
            "rental_id": rent["id"],
            "days": rent["days"],
            "price": rent["price"],
            "method": random.choice(PAY_METHODS),
            "created_at": created_at_str
        })
    return PAYMENTS

# --- export to CSV ---
def export_to_csv(data, filename):
    if not data:
        return
    keys = data[0].keys()
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        writer.writerows(data)
    print(f"✅ Saved {len(data)} rows to {filename}")

# --- contoh tes ---
if __name__ == "__main__":
    CUSTOMERS = generate_customers(40)   # generate 40 customers
    CARS = generate_cars(40)
    RENTALS = generate_rentals(CUSTOMERS, CARS)
    PAYMENTS = generate_payments(RENTALS)

    # export semua ke csv
    export_to_csv(CUSTOMERS, "customers.csv")
    export_to_csv(CARS, "cars.csv")
    export_to_csv(RENTALS, "rentals.csv")
    export_to_csv(PAYMENTS, "payments.csv")
