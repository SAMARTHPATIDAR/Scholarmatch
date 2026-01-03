# db/import_csv.py
import pandas as pd
from db.models import Scholarship, init_db
from db.database import SessionLocal
from datetime import datetime

def import_csv(path="..../data/scholarships.csv"):
    # Adjust path if running from backend/
    df = pd.read_csv(path)
    session = SessionLocal()
    count = 0
    for _, row in df.iterrows():
        # Basic mapping with safe defaults
        try:
            deadline = None
            if pd.notna(row.get("deadline")):
                deadline = pd.to_datetime(row.get("deadline")).date()
        except Exception:
            deadline = None

        s = Scholarship(
            name=str(row.get("name","")).strip(),
            provider=str(row.get("provider","")).strip(),
            description=str(row.get("description","")).strip(),
            state=str(row.get("state","")).strip(),
            category=str(row.get("category","")).strip(),
            min_cgpa=float(row.get("min_cgpa") or 0.0),
            income_limit=int(row.get("income_limit") if pd.notna(row.get("income_limit")) else 0),
            deadline=deadline,
            apply_link=str(row.get("apply_link","")).strip()
        )
        session.add(s)
        count += 1
    session.commit()
    session.close()
    print(f"Imported {count} scholarships")

if __name__ == "__main__":
    # create tables first
    init_db()
    # Update this path to point to your CSV
    import_csv(path="../data/scholarships.csv")
