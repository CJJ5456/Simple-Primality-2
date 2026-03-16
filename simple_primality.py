"""
Filename: simple_primality.py
Author: <Givens,CJ>
Created: <DATE>
Instructor: Holtslander
"""

def prime():
    num = int(input("Enter a number:\n"))
    
    is_prime = True

    if num <= 1:
        is_prime = False
    else:
        for i in range(2, num):
            if num % i == 0:
                is_prime = False

    if is_prime:
        print("That number is prime.")
    else:
        print("That number is not prime.")


# You should not need to change any code below this point
def main():
    print("This program will determine the primality of a number.")
    running = "y"
    while running == "y":
        prime()
        running = input("Check another number? (y/N)\n").lower()
    print("Thank you for using this primality program!")

if __name__ == "__main__":
    main()