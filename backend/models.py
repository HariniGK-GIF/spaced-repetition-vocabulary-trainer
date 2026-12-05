from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Float
from sqlalchemy.orm import relationship
from datetime import datetime
from backend.database import Base


class Word(Base):
    __tablename__ = "words"

    id = Column(Integer, primary_key=True, index=True)
    word = Column(String, nullable=False)
    definition = Column(String, nullable=False)
    language = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    easiness_factor = Column(Float, default=2.5)
    repetition = Column(Integer, default=0)
    interval = Column(Integer, default=0)
    next_review = Column(DateTime, default=datetime.utcnow)

    reviews = relationship(
        "Review",
        back_populates="word",
        cascade="all, delete-orphan"
    )


class Review(Base):
    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True, index=True)
    word_id = Column(Integer, ForeignKey("words.id"), nullable=False)
    review_date = Column(DateTime, default=datetime.utcnow)
    score = Column(Integer, nullable=False)
    interval = Column(Integer)
    easiness_factor = Column(Float)
    repetition = Column(Integer)
    next_review = Column(DateTime)

    word = relationship("Word", back_populates="reviews")