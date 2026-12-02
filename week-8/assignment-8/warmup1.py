#Warmup 1: Validate Numeric Input

def get_numeric_input():
    while True:
        user_input = input("Enter a number: ")
       
        try:
            # Try to convert the input to a float
            numeric_value = float(user_input)
            print("You entered: ", user_input)
            return numeric_value
        except ValueError:
            print("That's not a valid number.Try again.")

get_numeric_input()