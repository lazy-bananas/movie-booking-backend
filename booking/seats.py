from db.connection import get_db_cursor

def book_seat(seat_column,num_seat,movie_id,time_1,user):
    with get_db_cursor(commit=True) as csr:
        if csr is None:
            return
        
        allowed_columns = ['front_seats', 'middle_seats', 'back_seats']

        if seat_column not in allowed_columns:
            print("Invalid seat column.")
            return
        
        csr.execute(f"SELECT {seat_column} FROM seats WHERE movie_id = %s AND timing =%s",(movie_id,time_1))
        res = csr.fetchone()
        if not res:
            print("Invalid movie ID or timing.")
            return
        
        available= res[0]
        
        if available >= num_seat:
            print("Your seats have been successfully booked")
            print("Thanks for choosing our service")
		    
            csr.execute(f"UPDATE seats SET available_seats = available_seats-%s, {seat_column}={seat_column}-%s WHERE movie_id=%s AND timing=%s",(num_seat,num_seat,movie_id,time_1))
            csr.execute("INSERT INTO bookings (username,movie_id, show_time, seat_type, num_seats) VALUES (%s,%s,%s,%s,%s)",(user,movie_id,time_1,seat_column, num_seat))
        
        else:
            print(f"Sorry! Only {available} seats are available in selected category.")
            print("Try booking another centre.")
            timeslot(movie_id,time_1,user)

def timeslot(movie_id,time_1,user):
    try:
        num_seat =int(input("How many seats you want to book? "))
    except ValueError:
        print("Invalid input!!! Enter a valid number of seats")
        return
    
    with get_db_cursor() as csr:
        if csr is None:
            return
        csr.execute("SELECT available_seats,front_seats,middle_seats,back_seats FROM seats WHERE movie_id=%s AND timing=%s",(movie_id,time_1))
        res= csr.fetchone()
        
        if not res:
            print("No seats available!!!")
            return
        
        available= res[0]
        result= list(res[:])
        print("\n[Available seats, Front seats, Middle seats, Back seats]")
        print(result)
        
        if available < num_seat:
            print("Not enough seats available. Please select a different show or fewer seats.")
            return
    
        print("Select your seat(s) type:")
        print("1. Front rows\n2. Middle rows\n3. Back rows")
        try:
            seat_choice = int(input('Choose your seat category (1-3): '))
        except ValueError:
            print("Please enter a number!!!")
            return
    
        if seat_choice==1:
            book_seat('front_seats',num_seat,movie_id,time_1,user)
        elif seat_choice==2:
            book_seat('middle_seats',num_seat,movie_id,time_1,user)
        elif seat_choice==3:
            book_seat('back_seats',num_seat,movie_id,time_1,user)
        else:
            print("Invalid seat choice")
