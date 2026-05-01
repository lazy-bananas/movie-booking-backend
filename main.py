from auth.auth_flow import auth_user

#____MAIN PROGRAM___
try:
	if __name__== "__main__":
		auth_user()
except EOFError:
	exit()
except KeyboardInterrupt:
    print("\nExiting...")
    exit()
