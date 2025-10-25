from sqlalchemy import create_engine

engine = create_engine("postgresql://postgres:letmein@localhost:5432/hiv_dr")

try:
    with engine.connect() as connection:
        print("✅ Connected to PostgreSQL!")
except Exception as e:
    print("❌ Connection failed:", e)