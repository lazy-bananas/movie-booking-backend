from db.connection import get_db_cursor

def cancel_seat():
    print("\n--- Cancel Seat Booking ---")
    user_name = input("Enter your username: ").strip()
    city = input("Enter the city of your booking: ").strip().title()
    movie = input("Enter the movie name: ").strip().title()
    timing = input("Enter the show timing: ").strip()
    seat_type = input("Enter your seat type (front/middle/back): ").strip().lower()
    
    try:
        num_cancel = int(input("How many seats do you want to cancel? "))
    except ValueError:
        print("Invalid number.")
        return

    if num_cancel <= 0:
        print("Number of seats must be greater than zero.")
        return
    
    seat_map = {
        "front": "front_seats",
        "middle": "middle_seats",
        "back": "back_seats"
    }
    
    column = seat_map.get(seat_type)
    
    if not column:
        print("Invalid seat type.")
        return

    with get_db_cursor(commit=True) as csr:
        if csr is None:
            return

        csr.execute("SELECT movie_id FROM movie WHERE movie=%s AND city=%s", (movie, city))
        result = csr.fetchone()
        if not result:
            print("Invalid movie or city.")
            return
        movie_id = result[0]

        csr.execute(
            """
            SELECT booking_id, num_seats
            FROM bookings
            WHERE username=%s AND movie_id=%s AND show_time=%s AND seat_type=%s
            ORDER BY booking_date, booking_id
            """,
            (user_name, movie_id, timing, column)
        )
        bookings = csr.fetchall()

        total_booked = sum(booking[1] for booking in bookings)
        if total_booked == 0:
            print("No matching booking found.")
            return

        if total_booked < num_cancel:
            print(f"You only have {total_booked} booked seat(s) for this show and category.")
            return

        csr.execute(
            f"UPDATE seats SET available_seats = available_seats + %s, {column} = {column} + %s WHERE movie_id=%s AND timing=%s",
            (num_cancel, num_cancel, movie_id, timing)
        )

        seats_left_to_cancel = num_cancel
        for booking_id, booked_seats in bookings:
            if seats_left_to_cancel <= 0:
                break

            if booked_seats <= seats_left_to_cancel:
                csr.execute("DELETE FROM bookings WHERE booking_id=%s", (booking_id,))
                seats_left_to_cancel -= booked_seats
            else:
                csr.execute(
                    "UPDATE bookings SET num_seats = num_seats - %s WHERE booking_id=%s",
                    (seats_left_to_cancel, booking_id)
                )
                seats_left_to_cancel = 0

        print("Booking successfully cancelled.")
	
