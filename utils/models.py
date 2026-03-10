from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, JSON, ForeignKey, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime
import os

Base = declarative_base()

class Company(Base):
    __tablename__ = 'companies'
    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    analyses = relationship("Analysis", back_populates="company")

class Analysis(Base):
    __tablename__ = 'analyses'
    id = Column(Integer, primary_key=True)
    company_id = Column(Integer, ForeignKey('companies.id'))
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Financial Data
    revenue = Column(String)
    profit = Column(String)
    risk_score = Column(Float)
    financial_json = Column(JSON)
    five_cs_json = Column(JSON)
    
    # Raw Data Store
    raw_text = Column(Text)
    qualitative_notes = Column(Text)
    
    # Recommendations
    loan_amount = Column(Float)
    interest_rate = Column(Float)
    decision = Column(String)
    
    company = relationship("Company", back_populates="analyses")

class AuditLog(Base):
    __tablename__ = 'audit_logs'
    id = Column(Integer, primary_key=True)
    timestamp = Column(DateTime, default=datetime.utcnow)
    action = Column(String)
    details = Column(Text)

# Setup Engine
DB_URL = "sqlite:///d:/FinsightAI/finsight_ai.db"
engine = create_engine(DB_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db():
    Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        return db
    finally:
        db.close()
