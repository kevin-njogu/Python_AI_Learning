user_input = input("Please enter your preferred ticket seat: ").strip().lower()

match user_input:
    case "sleeper":
        print("Sleeper")
    case "ac":
        print("AC")
    case "general":
        print("General")
    case "luxury":
        print("Luxury")
    case _:
        print("Invalid input")
