Feature: Movie Ticket Booking

Scenario 1: Successful booking reduces seats
  Given a movie has 20 available seats
  And a customer is 25 years old
  When the customer books 2 tickets
  Then the booking is successful
  And 18 seats remain available

Scenario 2: Booking all remaining seats
  Given a movie has 5 available seats
  And a customer is 30 years old
  When the customer books 5 tickets
  Then the booking is successful
  And 0 seats remain available

Scenario 3: Customer exactly 13 can book
  Given a movie has 10 available seats
  And a customer is 13 years old
  When the customer books 1 ticket
  Then the booking is successful
  And 9 seats remain available

Scenario 4: Underage customer is rejected
  Given a movie has 20 available seats
  And a customer is 12 years old
  When the customer books 2 tickets
  Then the booking fails with "Customer does not meet age requirement"
  And 20 seats remain available

Scenario 5: Zero tickets is rejected
  Given a movie has 20 available seats
  And a customer is 25 years old
  When the customer books 0 tickets
  Then the booking fails with "Invalid ticket quantity"
  And 20 seats remain available

Scenario 6: More tickets than available seats
  Given a movie has 3 available seats
  And a customer is 25 years old
  When the customer books 5 tickets
  Then the booking fails with "Not enough seats available"
  And 3 seats remain available

Scenario 7: Sold-out movie rejects booking
  Given a movie has 0 available seats
  And a customer is 25 years old
  When the customer books 1 ticket
  Then the booking fails with "Movie sold out"
  And 0 seats remain available