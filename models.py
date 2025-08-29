from sqlalchemy import Column, Text, String
from database import Base
import uuid

class Tasks(Base):
 __tablename__ = "tasks"
 uuid = Column(Text, primary_key=True, index=True, default=str(uuid.uuid4()))
 title = Column(String, index=True)
 description = Column(String, index=True)
 status = Column(String, default="создано")