from db.connection import get_db_cursor
from booking.centre import centre
from booking.shows import show_time


def show_movie():
    with get_db_cursor() as csr:
        if csr is None:
            return
        csr.execute("SELECT movie, slot_1, slot_2, slot_3, slot_4 FROM movie")
        data = csr.fetchall()
        if not data:
            print("No movies are available.")
            return
        
        print("Available movies and Shows.\n")
        print("Movie | 1st Show | 2nd Show | 3rd Show | 4th Show\n")
        for i in data:
            print(i, "\n\n")


def movies(user):
    print("="*20)
    print("Select your movie!")
    print("="*20)
    
    with get_db_cursor() as csr:
        if csr is None:
            return
        csr.execute("SELECT movie_id, movie FROM movie")
        movie_data = csr.fetchall()
        
    movie_map = {i+1: row[1] for i, row in enumerate(movie_data)}
    movie_map[len(movie_map) + 1] = "Exit"
    
    try:
        choice = int(input("Enter your choice (number): "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        return

    movie = movie_map.get(choice)
    
    if movie == "Exit":
        print("Thank you for visiting")
        exit()
        
    if movie:
        city = centre()
        if city in ["Ghaziabad", "Meerut", "Delhi"]:
            show_time(city, movie, user)
        else:
            print("Invalid city selected!!!")
    else:
        print("Invalid movie choice!!!")
	