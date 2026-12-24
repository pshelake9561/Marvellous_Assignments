#1. Write a program which accepts length and width of rectangle and print area.
def area_of_rectangle(length,width):
    area = length * width
    return area

def main():
    L = int(input("Enter length of rectangle: "))
    W = int(input("Enter width of rectangle: "))
    Ans = area_of_rectangle(L, W)
    print("Area of Rectangle is: ", Ans)

if __name__ == "__main__":
    main()