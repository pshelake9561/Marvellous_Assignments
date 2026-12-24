#3. Write a program which accepts one number and checks whether its perfect number or not.
def perfect_no(No):
    s = 0
    for i in range(1,No):
        if No % i == 0:
            s = s + i

    if s == No:
        print("Number is Perfect number")
    else:
        print("Number is not Perfect number")


def main():
    No = int(input("Enter a number: "))
    perfect_no(No)

if __name__ == "__main__":
    main()