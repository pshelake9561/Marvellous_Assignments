#5. Write a program which accepts one number and checks whether it is palindrome or not.

def palindrome(No):
    p = ""
    for i in range((len(No)-1), -1, -1):
        p = p + No[i]
    
    print(p)
    if No == p:
        print("Number is palindrome")
    else:
        print("Number is not palindrome")

def main():
    No = input("Enter a number: ")
    palindrome(No)

if __name__ == "__main__":
    main()