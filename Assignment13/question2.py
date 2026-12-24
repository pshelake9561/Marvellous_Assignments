#2. Write a program which accepts radius o circle and prints area of circle.
def area_of_circle(radius):
    PI = 3.14
    area = PI * radius * radius
    return area

def main():
    r = int(input("Enter the radius: "))
    Ans = area_of_circle(r)
    print("Area of circle is: ", Ans)

if __name__ == "__main__":
    main()