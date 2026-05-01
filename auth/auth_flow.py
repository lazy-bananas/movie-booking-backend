from auth.signup import signup
from auth.login import login
from menu import menu

def auth_user():
	print("Welcome to movie booking system.")
	while True:
		choice = input("\nDo you have an account? (Y/N): ").strip().lower()
		if choice in ['y', 'yes']:
			for i in range(3):
				user = login()
				if user:
					menu(user)
					return user
				print(f"Attempts left: {2 - i}")
			print("Too many failed login attempts.")
			return None
		elif choice in ['n', 'no']:
			for i in range(3):
				user = signup()
				if user:
					menu(user)
					return user
				print(f"Attempts left: {2 - i}")
			print("Too many failed sign-up attempts.")
			return None
		else:
			exit()