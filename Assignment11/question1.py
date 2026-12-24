#1. Write a program which accepts one number and checks whether it is prime or not.

def prime(No):
    if No <= 1:
        return False
    
    for i in range(2,No):
        if No % i == 0:
            return False
    
    return True
            

def main():
    No = int(input("Enter a number: "))
    Ans = prime(No)
    if Ans == True:
        print("Prime")
    else:
        print("Not Prime")

if __name__ == "__main__":
    main()