from datetime import datetime
from typing import List, Tuple
from dataclasses import replace
from models import User, Book, Reservation, LibraryState

def register_user(state: LibraryState, user: User) -> LibraryState:
    return replace(state, users={**state.users, user.user_id: user})

def search_books(state: LibraryState, query: str) -> List[Book]:
    query_lower = query.lower()
    return [book for book in state.books.values() 
            if query_lower in book.title.lower() or query_lower in book.author.lower()]

def reserve_book(state: LibraryState, reservation: Reservation) -> Tuple[LibraryState, str]:
    book = state.books.get(reservation.book_id)
    if not book:
        return state, "Book not found"
    
    if book.available_copies > 0:
        updated_book = replace(book, available_copies=book.available_copies - 1)
        updated_reservation = replace(reservation, status='ready')
        return replace(
            state,
            books={**state.books, book.book_id: updated_book},
            reservations={**state.reservations, reservation.reservation_id: updated_reservation}
        ), f"Book reserved! Pick up within 24 hours"
    else:
        updated_reservation = replace(reservation, status='waiting')
        current_waitlist = state.waitlist.get(book.book_id, [])
        return replace(
            state,
            reservations={**state.reservations, reservation.reservation_id: updated_reservation},
            waitlist={**state.waitlist, book.book_id: current_waitlist + [reservation.reservation_id]}
        ), "Added to waitlist. You'll be notified when available"

def borrow_book(state: LibraryState, reservation_id: str) -> Tuple[LibraryState, str]:
    reservation = state.reservations.get(reservation_id)
    if not reservation or reservation.status != 'ready':
        return state, "Reservation not ready"
    
    updated_reservation = replace(reservation, status='borrowed', borrowed_at=datetime.now())
    return replace(
        state,
        reservations={**state.reservations, reservation_id: updated_reservation}
    ), "Book borrowed successfully"

def calculate_fine(borrowed_at: datetime, days_limit: int = 7, fine_per_day: float = 1.0) -> float:
    days_borrowed = (datetime.now() - borrowed_at).days
    overdue_days = max(0, days_borrowed - days_limit)
    return overdue_days * fine_per_day

def return_book(state: LibraryState, reservation_id: str) -> Tuple[LibraryState, str]:
    reservation = state.reservations.get(reservation_id)
    if not reservation or reservation.status != 'borrowed':
        return state, "Invalid return"
    
    fine = calculate_fine(reservation.borrowed_at)
    book = state.books[reservation.book_id]
    
    waitlist = state.waitlist.get(book.book_id, [])
    if waitlist:
        next_reservation_id = waitlist[0]
        next_reservation = state.reservations[next_reservation_id]
        updated_next_reservation = replace(next_reservation, status='ready', reserved_at=datetime.now())
        
        return replace(
            state,
            reservations={
                **state.reservations,
                reservation_id: replace(reservation, status='returned'),
                next_reservation_id: updated_next_reservation
            },
            waitlist={**state.waitlist, book.book_id: waitlist[1:]}
        ), f"Book returned. Fine: ${fine:.2f}. Next person notified"
    else:
        updated_book = replace(book, available_copies=book.available_copies + 1)
        return replace(
            state,
            books={**state.books, book.book_id: updated_book},
            reservations={**state.reservations, reservation_id: replace(reservation, status='returned')}
        ), f"Book returned. Fine: ${fine:.2f}"

def create_initial_state() -> LibraryState:
    return LibraryState(users={}, books={}, reservations={}, waitlist={})
