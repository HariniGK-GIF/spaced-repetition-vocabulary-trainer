from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from datetime import datetime, timedelta

from backend.database import Base, engine, get_db
from backend.models import Word, Review
from backend.schemas import WordCreate, WordResponse, ReviewCreate


# Create database tables if they do not already exist
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Spaced Repetition Vocabulary Trainer",
    description="A vocabulary learning application using the SM-2 algorithm",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Home route
@app.get("/")
def home():
    return {
        "message": "Welcome to Spaced Repetition Vocabulary Trainer API"
    }


# Add a new word
@app.post("/words/", response_model=WordResponse)
def create_word(word: WordCreate, db: Session = Depends(get_db)):

    new_word = Word(
        word=word.word,
        definition=word.definition,
        language=word.language
    )

    db.add(new_word)
    db.commit()
    db.refresh(new_word)

    return new_word


# Get words that are due for review
@app.get("/words/")
def get_all_words(db: Session = Depends(get_db)):
    words = db.query(Word).all()
    return words
@app.get("/words/due/")
def get_due_words(db: Session = Depends(get_db)):

    current_time = datetime.utcnow()

    words = db.query(Word).filter(
        Word.next_review <= current_time
    ).all()

    return words


# Review a word using the SM-2 algorithm
@app.post("/words/{word_id}/review/")
def review_word(
    word_id: int,
    review: ReviewCreate,
    db: Session = Depends(get_db)
):

    word = db.query(Word).filter(
        Word.id == word_id
    ).first()

    if not word:
        raise HTTPException(
            status_code=404,
            detail="Word not found"
        )

    score = review.score

    if score < 3:
        word.repetition = 0
        word.interval = 1

    else:
        if word.repetition == 0:
            word.interval = 1

        elif word.repetition == 1:
            word.interval = 6

        else:
            word.interval = round(
                word.interval * word.easiness_factor
            )

        word.repetition += 1

    word.easiness_factor = max(
        1.3,
        word.easiness_factor + (
            0.1 - (5 - score) * (
                0.08 + (5 - score) * 0.02
            )
        )
    )

    word.next_review = (
        datetime.utcnow() + timedelta(days=word.interval)
    )

    new_review = Review(
        word_id=word.id,
        score=score,
        interval=word.interval,
        easiness_factor=word.easiness_factor,
        repetition=word.repetition,
        next_review=word.next_review
    )

    db.add(new_review)
    db.commit()
    db.refresh(word)

    return {
        "message": "Review saved successfully",
        "word_id": word.id,
        "score": score,
        "interval_days": word.interval,
        "next_review": word.next_review
    }


# Get review history
@app.get("/words/history/")
def get_review_history(db: Session = Depends(get_db)):

    history = db.query(Review).all()

    return history


# Delete a word
@app.delete("/words/{word_id}")
def delete_word(
    word_id: int,
    db: Session = Depends(get_db)
):

    word = db.query(Word).filter(
        Word.id == word_id
    ).first()

    if not word:
        raise HTTPException(
            status_code=404,
            detail="Word not found"
        )

    db.delete(word)
    db.commit()

    return {
        "message": "Word deleted successfully"
    }