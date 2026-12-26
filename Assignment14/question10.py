#10. Write a lambda function which accepts three numbers and return largest number.

def maximun(No1, No2, No3):
    if No1 > No2 and No1 > No3:
        print(f'Number {No1} is greater than {No2} and {No3}')
    elif No2 > No1 and No2 >No3:
        print(f'Number {No2} is greater than {No1} and {No3}')
    else:
        print(f'Number {No3} is greater than {No1} and {No2}')
 

def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))
    No3 = int(input("Enter third number: "))
    maximun(No1, No2, No3)

if __name__ == "__main__":
    main()