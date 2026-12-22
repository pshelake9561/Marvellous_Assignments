#5. Write a program which accepts one number and checks whether it is divisible by 3 and 5.

def div(No):
    if(No % 3 == 0 and No % 5 == 0):
        print("The number is divisible by 3 and 5")
    else:
        print("The number is not divisible by 3 and 5")

def main():
    div(15)


if __name__ == "__main__":
    main()