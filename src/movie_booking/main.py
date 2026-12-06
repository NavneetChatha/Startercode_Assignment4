from movie_booking.movie import Movie
from movie_booking.customer import Customer
from movie_booking.booking_system import BookingSystem


def main():
    movie = Movie("Inception", 20)
    customer = Customer("Alice", 25)
    system = BookingSystem()

    print(f"Movie: {movie.title} | Seats available: {movie.available_seats}")
    result = system.book_ticket(customer, movie, 2)
    print(f"Booking result: {result['message']}")
    print(f"Seats remaining: {movie.available_seats}")


if __name__ == "__main__":
    main()