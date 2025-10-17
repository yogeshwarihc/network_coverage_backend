# db_utils.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, Sample
from math import radians, cos, sin, asin, sqrt

ENGINE = None
SessionLocal = None

def init_db(db_url="sqlite:///coverage.db"):
    global ENGINE, SessionLocal
    ENGINE = create_engine(db_url, connect_args={"check_same_thread": False})
    SessionLocal = sessionmaker(bind=ENGINE)
    Base.metadata.create_all(bind=ENGINE)
    return ENGINE

def get_session():
    return SessionLocal()

# Haversine distance (meters)
def haversine_m(lat1, lon1, lat2, lon2):
    R = 6371000
    lat1, lon1, lat2, lon2 = map(radians, [lat1, lon1, lat2, lon2])
    dlon, dlat = lon2 - lon1, lat2 - lat1
    a = sin(dlat/2)**2 + cos(lat1)*cos(lat2)*sin(dlon/2)**2
    return 2 * R * asin(sqrt(a))
