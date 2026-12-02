#Warmup 2: Safe Division

def safe_division():
    while True:
        numerator_input = input("Enter the numerator: ")
        denominator_input = input("Enter the denominator: ")

        try:
            
            numerator = float(numerator_input)
            denominator = float(denominator_input)

            
            if denominator == 0:
                print("Denominator cannot be zero. Please try again.")
                continue

            result = numerator / denominator
            print(f"The result of {numerator} divided by {denominator} is: {result}")
            return result
        except ZeroDivisionError:
            print("Can't divide by zero — please try a non-zero denominator.") 

safe_division()