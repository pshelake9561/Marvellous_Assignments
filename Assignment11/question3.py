#3. Write a program which accepts one number and print sum of digits.
def digits_sum(No):
    sum = 0 
    for i in No:
        sum = sum + int(i)

    return sum

def main():
    No = input("Enter a number: ")
    Ans = digits_sum(No)
    print("Sum of digits is: ", Ans)

if __name__ == "__main__":
    main()