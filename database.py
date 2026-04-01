

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-64d20a60f39547e2820fe5b5ebc1634c-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzUwNDIzODcsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ0OGM1LTQ5MDEtN2Y2Mi1iMTViLWRlMTViNzRmMmMwOCJdfSwicnciOnsibnMiOlsiMDE5ZDQ4YzUtNDkwMS03ZjYyLWIxNWItZGUxNWI3NGYyYzA4Il19fSwicmlkIjoiM2NlYWU0ZGMtOWFhMS00MjU0LWI5ZjAtNTM5NzFhZjdlZGFlIn0.hQ9a34ptk_zgxH9Mqnj7GovCQYJ2ECTnD1eG1uo3FA6TSUVRiAeTImA7t6tW14H_OnMObuVDiHDwn2kZyM9ABw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

