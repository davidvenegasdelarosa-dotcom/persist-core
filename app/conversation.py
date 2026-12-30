from datetime import datetime, timezone
from sqlachemy import Column, Integer, String, DateTime, Text, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Conversation(Base): "Representa una conversacion compartida entre diferentes usuarios y/o modelos"
    __tablename__ = "conversations"
    
    id = Column(Integer, primary_key = True, index = True)
    title = Column(string(200), nullable = True)

    created_at = Column(DateTime(timezone = True), default = lambda: datetime.now(timezone.utc), nullable = False)

    updated_at = Column(DateTime(timezone = True), default = lambda: datetime.now(timezone.utc), onupdate = lambda: datetime.now(timezone.utc), nullable = False)

    messages = relationship("Message", back_populates = "conversation", cascade = "all, delete-orphan", order_by = "Message.created_at")


class Message(Base): "Representa un unico mensaje dentro de una conversacion"
    
    __tablename__ = "messages"
    
    id = Column(Integer, primary_key = True, index = True)

    conversation_id = Column(Integer, ForeignKey("conversations.id"), nullable = False, index = True)

    speaker_id = Column(string(100), nullable = False)

    model = Column(string(100), nullable = False)

    role = Column(string(100), nullable = False)

    content = Column(Text, nullable = False)

    created_at = Column(DateTime(timezone = True), default = lambda: datetime.now(timezone.utc), nullable = False)

    conversation = relationship("Conversation", back_populates = "messages")
