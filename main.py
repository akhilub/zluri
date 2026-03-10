from datetime import datetime
from dataclasses import replace
from models import User, Book, Reservation
from logic import *

def main():
    state = create_initial_state()
    
    # Register users
    user1 = User("u1", "Alice", "alice@email.com")
    user2 = User("u2", "Bob", "bob@email.com")
    state = register_user(state, user1)
    state = register_user(state, user2)
    
    # Add books
    book1 = Book("b1", "Python Programming", "John Doe", 2, 2)
    book2 = Book("b2", "Functional Programming", "Jane Smith", 1, 1)
    state = replace(state, books={"b1": book1, "b2": book2})
    
    # Search books
    results = search_books(state, "python")
    print(f"Search results: {[b.title for b in results]}")
    
    # Reserve book (copy available)
    res1 = Reservation("r1", "u1", "b1", datetime.now(), "pending")
    state, msg = reserve_book(state, res1)
    print(f"Reservation 1: {msg}")
    
    # Borrow book
    state, msg = borrow_book(state, "r1")
    print(f"Borrow: {msg}")
    
    # Reserve same book (no copy available - waitlist)
    res2 = Reservation("r2", "u2", "b2", datetime.now(), "pending")
    state, msg = reserve_book(state, res2)
    print(f"Reservation 2: {msg}")
    
    res3 = Reservation("r3", "u1", "b2", datetime.now(), "pending")
    state, msg = reserve_book(state, res3)
    print(f"Reservation 3: {msg}")
    
    # Return book (notifies waitlist)
    state, msg = return_book(state, "r2")
    print(f"Return: {msg}")
    
    print(f"\nFinal state - Available copies: {state.books['b2'].available_copies}")
    print(f"Waitlist for b2: {state.waitlist.get('b2', [])}")

if __name__ == "__main__":
    main()
