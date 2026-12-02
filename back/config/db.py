import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, MetaData

load_dotenv()

engine = create_engine(os.environ["DATABASE_URL"])
meta = MetaData()

conn = engine.connect()