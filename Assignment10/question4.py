#4. Write a program which accepts one number and prints all even numbers till that number.

def Sum_even(No):
    Sum = 0
    for i in range(1,No+1):
        if i % 2 == 0:
            print(i)

def main():
    No = int(input("Enter a number: "))
    Sum_even(No)

if __name__ == "__main__":
    main()