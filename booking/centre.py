def centre():
    print("Available cities are -->\nGhaziabad \nMeerut \nDelhi")
    print("--"*20)
    print("These are the available centres!")
    print("--"*20)
    city=input("Enter your city from the available centres: ")
    return city.strip().title()