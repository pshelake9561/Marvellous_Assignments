#5. Write a program which accept one number and prints that many numbers in reverse order
def reverse_series(No):
    for i in range(No, 0, -1):
        print(i, end = " ")

def main():
    No = int(input("Enter a number: "))
    reverse_series(No)

if __name__ == "__main__":
    main()