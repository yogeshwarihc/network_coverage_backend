# models.py
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, Float, String

Base = declarative_base()

class Sample(Base):
    __tablename__ = "samples"
    id = Column(Integer, primary_key=True, autoincrement=True)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    operator = Column(String(64))
    network_type = Column(String(32))
    signal_strength = Column(Integer)   # dBm
    timestamp = Column(String(64))      # ISO time
