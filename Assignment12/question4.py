#4. Write a program which accept one number and prints that many numbers starting from 1.
def series(No):
    for i in range(1,No+1):
        print(i, end = " ")

def main():
    No = int(input("Enter a number: "))
    series(No)

if __name__ == "__main__":
    main()