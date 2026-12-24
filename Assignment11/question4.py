#4. Write a program which accpets one number and prints reverse of that number.
def reverse_digit(No):
    s = ""
    for i in range((len(No)-1), -1, -1):
        s = s + No[i]
    print("432")
    print(s)

def main():
    No = input("Enter a number: ")
    reverse_digit(No)

if __name__ == "__main__":
    main()
