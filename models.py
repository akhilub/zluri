from datetime import datetime
from typing import Dict, List, Optional
from dataclasses import dataclass

@dataclass(frozen=True)
class User:
    user_id: str
    name: str
    email: str

@dataclass(frozen=True)
class Book:
    book_id: str
    title: str
    author: str
    total_copies: int
    available_copies: int

@dataclass(frozen=True)
class Reservation:
    reservation_id: str
    user_id: str
    book_id: str
    reserved_at: datetime
    status: str  # 'waiting', 'ready', 'borrowed'
    borrowed_at: Optional[datetime] = None

@dataclass(frozen=True)
class LibraryState:
    users: Dict[str, User]
    books: Dict[str, Book]
    reservations: Dict[str, Reservation]
    waitlist: Dict[str, List[str]]  # book_id -> [reservation_ids]
