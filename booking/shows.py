from db.connection import get_db_cursor
from booking.seats import timeslot

def show_time(city, movie, user):
    print('Timings of the show->')
    with get_db_cursor() as csr:
        if csr is None:
            return
        csr.execute("SELECT slot_1, slot_2, slot_3, slot_4, movie_id FROM movie WHERE city=%s AND movie=%s", (city, movie))
        result = csr.fetchone()
        
    if not result:
        print("No data found for that city and movie!!!!")
        return
        
    slots = list(result[:4])
    print("|".join(slots))
    movie_id = result[4]
    
    while True:  # to get an allotted time slot
        time_1 = input("Enter your preferred show time: ")
        if time_1 in slots:
            timeslot(movie_id, time_1, user)
            break
        else:
            print("Sorry, no shows available at that time!")


