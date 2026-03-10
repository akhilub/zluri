## Core Components:

(data structures) in `models.py`  with all immutable data structures

- Immutable data structures using frozen dataclasses (User, Book, Reservation, LibraryState)

(business logic) in `logic.py`  with all pure functions for state transformations

- Pure functions for all operations (no side effects)

- State transformations return new state objects

(entry point) is `main.py`  to demonstrate the system 

(usage) via `example.py` - Demonstrates all requirements:

1. ✅ User registration

2. ✅ Book search (by title/author)

3. ✅ Book reservation with two paths:

    - Copy available → reserve for 24hr pickup
    - No copy → waitlist with notification

4. ✅ Book return with fine calculation (>7 days = $1/day)

## Key Functional Programming Features:

- **Immutability:** All data structures are frozen

- **Pure functions:** No side effects, same input = same output

- **State management:** New state returned, never mutated

- **Composition:** Functions transform state through pipelines

Run `python3 main.py` to see it in action!

