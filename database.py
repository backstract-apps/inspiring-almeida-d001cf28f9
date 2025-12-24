

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-44802b6e0f38440489ef44e02b294aa7-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY1NzYzNjcsInAiOnsicm9hIjp7Im5zIjpbIjEwYmQyNjAyLTg3MmEtNGZhYi04NDIwLWM0ZjZkNjAwYTM1MCJdfSwicnciOnsibnMiOlsiMTBiZDI2MDItODcyYS00ZmFiLTg0MjAtYzRmNmQ2MDBhMzUwIl19fSwicmlkIjoiNzc5NDkzMzQtYzk1OC00N2ExLTk4ZTQtY2JhYmU0YjRhYmU3In0.GDNxePHIHs1AIP_LJzpPUNjfnZ4ysLXIhAQH350S9bhqND7CRESn5eTI7I2tS2LvQs1-YpoOrk1Z1gU0uaM_Dg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

