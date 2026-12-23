#1. Write a program that accepts one number and prints multiplication table of that number.
def table(No):
    for i in range(1,11):
        i = No * i
        print(i)

def main():
    No = int(input("Enter a number: "))
    table(No)

if __name__ == "__main__":
    main()