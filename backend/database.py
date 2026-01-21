from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql://neondb_owner:npg_KSUMOARLrX89@ep-super-mode-ahwm8zpz-pooler.c-3.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"

engine = create_engine(DATABASE_URL)
#helps to connect with database

session = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)