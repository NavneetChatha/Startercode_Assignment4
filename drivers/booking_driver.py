from movie_booking.movie import Movie
from movie_booking.customer import Customer
from movie_booking.booking_system import BookingSystem


class BookingDriver:
    """Application Driver Layer.

    Acceptance tests talk to this class using business language
    (movie, customer, book tickets). Only this class knows how those
    ideas map to the application's actual classes.
    """

    def __init__(self):
        self._system = BookingSystem()
        self._movie = None
        self._customer = None
        self._result = None

    # ---- Given: set up the situation ----
    def given_movie_with_seats(self, seats):
        self._movie = Movie("Test Movie", seats)

    def given_customer_aged(self, age):
        self._customer = Customer("Test Customer", age)

    # ---- When: perform the action ----
    def when_customer_books(self, tickets):
        self._result = self._system.book_ticket(
            self._customer, self._movie, tickets
        )

    # ---- Then: ask about the outcome ----
    def booking_succeeded(self):
        return self._result["success"] is True

    def booking_message(self):
        return self._result["message"]

    def seats_available(self):
        return self._movie.available_seats