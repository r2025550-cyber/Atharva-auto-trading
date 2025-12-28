from sqlalchemy import Column,Integer,String,DateTime
from datetime import datetime
from app.database.db import Base
class UpstoxToken(Base): __tablename__="upstox_tokens"; id=Column(Integer,primary_key=True); access_token=Column(String); expires_at=Column(DateTime); created_at=Column(DateTime,default=datetime.utcnow)
