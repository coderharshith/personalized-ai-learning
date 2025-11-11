import pandas as pd

def make_training_frame_from_db():
    # Example feature synthesis from events + assessments
    from src.db.db import load_dataframe
    ev = load_dataframe("SELECT student_id, AVG(reading_time_min) as reading_time_min, AVG(attendance_rate) as attendance_rate, AVG(assignments_completed) as assignments_completed FROM events GROUP BY student_id")
    sc = load_dataframe("SELECT student_id, AVG(score) as avg_quiz_score FROM assessments GROUP BY student_id")
    df = ev.merge(sc, on="student_id", how="inner")
    return df