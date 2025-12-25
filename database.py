

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-59656b02d56f4a12a7196e0cdd772f06-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY2NzE2MDgsInAiOnsicm9hIjp7Im5zIjpbIjMzNmM3MmRlLWM3MmUtNDI0Yi1iZTNjLTUxZjVlODQwZDIwNiJdfSwicnciOnsibnMiOlsiMzM2YzcyZGUtYzcyZS00MjRiLWJlM2MtNTFmNWU4NDBkMjA2Il19fSwicmlkIjoiODM0NDU1ZmYtMTVlOS00MDViLTk1YTItYmVhM2I0MjFlODZlIn0.V2NRcVDnZl2_G2f-_p_RCgXpvx2UPqugNe43nf8kuBNBMADJfuX2H2DPQVOYAW4_Rlc-0_srS14a_aaoVrCaAA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

