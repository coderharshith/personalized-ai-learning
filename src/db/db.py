from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine
from src.config import MYSQL_URI


_engine: Engine | None = None

def get_engine() -> Engine:
    global _engine
    if _engine is None:
        _engine = create_engine(MYSQL_URI, pool_pre_ping=True)
    return _engine

def execute_sql(sql: str):
    eng = get_engine()
    with eng.begin() as conn:
        conn.execute(text(sql))

def load_dataframe(query: str):
    import pandas as pd
    eng = get_engine()
    return pd.read_sql(query, eng)




def write_dataframe(df, table_name: str, if_exists: str = "append"):
    eng = get_engine()
    df.to_sql(table_name, eng, if_exists=if_exists, index=False)