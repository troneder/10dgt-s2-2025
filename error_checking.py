#Error checking
#Author: Tyrone Chen
#Date: 22/10/2025
#Version 1

# Code that tests whether a valid input is given (v1)
'''done = False
while not done:
    num = int(input("Please enter your value: "))
    done = True

print(f"The number that you entered is {num}.")'''

# Code that tests whether a valid input is given (v1.1)
# Use the try and except method to catch errors
'''done = False
while not done: 
    try: #This method tries for a valid input
        num = int(input("Please enter a number: "))
        done = True

    except ValueError:
        print("That is not a valid integer. \n")

print(f"The nubmer that you entered dis {num}.")'''























































# Code that tests whether a valid input is given (1.4)
# Use the function aprameteres to make my code
# more pythonic.

def valid_num(question, low, high):
    error = f"Whoops, that is not an integer between {low} and {high}"
    while True:
        try:
            response = int(input(question))
            # if reponse >= 0 and reponse <= 10:
            if low <= response <= high:
                break # This stops the loop

            else:
                print(f"{error}\n")
        except ValueError:
            print(error)
    return response # This makes the response available to be used

# Main routine

if __name__ == "__main__":
    num_1 = valid_num("Enter a number between 1 and 10 ",1,10)
    print(f"You entered {num_1}\n")

    num_2 = valid_num("Enter a number between 15 and 25 ",15,25)
    print(f"You entered {num_2}\n")

    num_3 = valid_num("Enter a number between 70 and 90 ",70,90)
    print(f"You entered {num_3}\n")

    # Multiply the result of num_1, num_2, and num_3
    multiply = num_1 * num_2 * num_3
    print(f"Your three numbers multiplied together are equal to {multiply}\n")

    # Adding the nubmers
    sum = num_1 + num_2 + num_3
    print(f"The total of {num_1}, {num_2} and {num_3} is {sum}\n")