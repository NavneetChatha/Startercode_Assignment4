import pytest
from drivers.booking_driver import BookingDriver


@pytest.fixture
def app():
    return BookingDriver()


# SUCCESS SCENARIOS

def test_successful_booking_reduces_available_seats(app):
    # Given a movie has 20 available seats
    app.given_movie_with_seats(20)
    # And a customer is 25 years old
    app.given_customer_aged(25)
    # When the customer books 2 tickets
    app.when_customer_books(2)
    # Then the booking is successful
    assert app.booking_succeeded()
    # And 18 seats remain available
    assert app.seats_available() == 18


def test_customer_can_book_all_remaining_seats(app):
    # Given a movie has 5 available seats
    app.given_movie_with_seats(5)
    # And a customer is 30 years old
    app.given_customer_aged(30)
    # When the customer books 5 tickets
    app.when_customer_books(5)
    # Then the booking is successful
    assert app.booking_succeeded()
    # And 0 seats remain available
    assert app.seats_available() == 0


def test_customer_exactly_13_can_book(app):
    # Given a movie has 10 available seats
    app.given_movie_with_seats(10)
    # And a customer is 13 years old
    app.given_customer_aged(13)
    # When the customer books 1 ticket
    app.when_customer_books(1)
    # Then the booking is successful
    assert app.booking_succeeded()
    # And 9 seats remain available
    assert app.seats_available() == 9


# FAILURE SCENARIOS 

def test_underage_customer_cannot_book(app):
    # Given a movie has 20 available seats
    app.given_movie_with_seats(20)
    # And a customer is 12 years old
    app.given_customer_aged(12)
    # When the customer books 2 tickets
    app.when_customer_books(2)
    # Then the booking fails
    assert not app.booking_succeeded()
    # And the message says the age requirement is not met
    assert app.booking_message() == "Customer does not meet age requirement"
    # And 20 seats remain available
    assert app.seats_available() == 20


def test_zero_tickets_is_rejected(app):
    # Given a movie has 20 available seats
    app.given_movie_with_seats(20)
    # And a customer is 25 years old
    app.given_customer_aged(25)
    # When the customer books 0 tickets
    app.when_customer_books(0)
    # Then the booking fails
    assert not app.booking_succeeded()
    # And the message says the quantity is invalid
    assert app.booking_message() == "Invalid ticket quantity"
    # And 20 seats remain available
    assert app.seats_available() == 20


def test_cannot_book_more_tickets_than_available_seats(app):
    # Given a movie has 3 available seats
    app.given_movie_with_seats(3)
    # And a customer is 25 years old
    app.given_customer_aged(25)
    # When the customer books 5 tickets
    app.when_customer_books(5)
    # Then the booking fails
    assert not app.booking_succeeded()
    # And the message says there are not enough seats
    assert app.booking_message() == "Not enough seats available"
    # And 3 seats remain available
    assert app.seats_available() == 3


def test_sold_out_movie_rejects_booking(app):
    # Given a movie has 0 available seats
    app.given_movie_with_seats(0)
    # And a customer is 25 years old
    app.given_customer_aged(25)
    # When the customer books 1 ticket
    app.when_customer_books(1)
    # Then the booking fails
    assert not app.booking_succeeded()
    # And the message says the movie is sold out
    assert app.booking_message() == "Movie sold out"
    # And 0 seats remain available
    assert app.seats_available() == 0