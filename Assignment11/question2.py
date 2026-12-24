#2. Write a program which accepts one number and print count of digits in that number.
def digits(No):
    count = len(No)
    print("count of digits: ",count)


def main():
    No = input("Enter a number: ")
    digits(No)

if __name__ == "__main__":
    main()