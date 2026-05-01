from booking.movies import show_movie, movies
from booking.cancel import cancel_seat


def menu(user):
	print("\n\n~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
	print(f"Welcome, {user}\n")

# To show movies bt default
	show_movie()

	print("\n1. Book Seats \n2. Cancel Seats \n3. Show Available Movies and Shows.\n4. Exit")
	try:
		operate = int(input("Enter which operation you want to perform (1-4): "))
	
	except ValueError:
		print("Please enter a number.")
		return
	
	if operate==1:
		movies(user)
	elif operate==2:
		cancel_seat()
	elif operate==3:
		show_movie()
	elif operate==4:
		exit()
	else:
		print("Invalid choice!!!")
		
	
	
