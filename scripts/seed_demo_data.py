import pandas as pd
from src.db.db import get_engine, execute_sql, write_dataframe
from pathlib import Path

from src.db import db as _db

BASE = Path(__file__).resolve().parents[1]


def main():
    # Ensure schema
    schema_sql = (BASE / "src" / "db" / "schema.sql").read_text()
    execute_sql(schema_sql)

    # Load CSVs
    students = pd.read_csv(BASE / "data" / "sample" / "students.csv")
    assessments = pd.read_csv(BASE / "data" / "sample" / "assessments.csv")

    # Map external to student IDs
    eng = get_engine()
    students.to_sql("students", eng, if_exists="append", index=False)

    # Join assessments to students
    with eng.begin() as conn:
        s_df = pd.read_sql("SELECT id, external_id FROM students", conn)
    a = assessments.merge(s_df, left_on="student_external_id", right_on="external_id")
    a.rename(columns={"id": "student_id"}, inplace=True)
    a = a[["student_id", "quiz_id", "score", "taken_at"]]
    a.to_sql("assessments", eng, if_exists="append", index=False)

    # Minimal events table
    import numpy as np
    events = s_df.rename(columns={"id": "student_id"})[["student_id"]].copy()
    events["reading_time_min"] = np.random.uniform(10, 120, len(events))
    events["attendance_rate"] = np.random.uniform(0.6, 1.0, len(events))
    events["assignments_completed"] = np.random.randint(1, 10, len(events))
    events["captured_at"] = pd.Timestamp.utcnow()
    events.to_sql("events", eng, if_exists="append", index=False)

    # Materials
    materials = pd.read_csv(BASE / "data" / "sample" / "materials.csv")
    materials.to_sql("materials", eng, if_exists="append", index=False)

    print("Demo data seeded.")


if __name__ == "__main__":
    main()