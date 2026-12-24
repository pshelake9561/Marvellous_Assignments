#5. Write a program which accepts marks and displays grade.
def Result(marks):
    if marks >= 75:
        print("Distinction")
    elif marks >= 60:
        print("First Class")
    elif marks >= 50:
        print("Second Class")
    else:
        print("Fail")

def main():
    marks = int(input("Enter Marks: "))
    Result(marks)

if __name__ == "__main__":
    main()
             