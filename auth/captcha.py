import random

def captcha():
	c = random.randint(1000,9999)
	print("CAPTCHA: ",c)
	trials=3
	while trials > 0:
		try:
			cpt = int(input("\nENTER CAPTCHA: "))
			if c==cpt:
				return True
			else:
				trials -= 1
				print(f"Wrong Captcha. {trials} attempts left.")
		except ValueError:
			trials -= 1
			print(f"Wrong Captcha. {trials} attempts left.")
			return False