from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import os
import pandas as pd

load_dotenv()

DATABASE_URL=os.getenv('DATABASE_URL')

engine=create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)

def test_connection():
    with engine.connect() as connection:
        print(connection.execute(text("SELECT version()")).scalar())

def upload_core_data(core_data):
    core_data.to_sql(
        name='core_profiles',
        con=engine,
        if_exists='replace',
        index=False,
        chunksize=10000
    )
    print(f"Uploaded {len(core_data)} records.")

# def execute_query(query, params=None):
#     with engine.connect() as connection:
#         result=pd.read_sql_query(
#             text(query),
#             connection,
#             params=params
#         )
#     return result

if __name__ == "__main__":
    test_connection
