from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

from app.config import settings

# The "engine" is the connection factory — it knows HOW to reach the database.
# Think of it as the phone line. It doesn't make calls by itself, but all calls
# go through it.
engine = create_engine(settings.DATABASE_URL)

# SessionLocal is a session factory. Each call to SessionLocal() creates a new
# "conversation" with the database. We configure it with:
#   autocommit=False  → we manually control when changes are saved
#   autoflush=False   → we manually control when data is sent to the DB
#   bind=engine       → sessions use our engine (phone line) to connect
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    """
    Base class for all database models.

    Every table we define (bookings, services, etc.) will inherit from this.
    When we create models in Phase 2, we'll write:
        class Booking(Base):
            __tablename__ = "bookings"
            ...

    We define Base now so that Alembic (the migration tool) can see all models
    that inherit from it and auto-detect schema changes.
    """
    pass


def get_db():
    """
    FastAPI dependency that provides a database session to each request.

    How it works:
    1. A request comes in → FastAPI calls get_db()
    2. A new session is created
    3. The session is "yielded" (given) to the endpoint function
    4. The endpoint does its work (queries, inserts, etc.)
    5. When the endpoint finishes (or crashes), the "finally" block runs
    6. The session is closed — the "phone call" ends cleanly

    This pattern ensures we never leak database connections, even if an
    error occurs mid-request.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
