#1. Write a program which accept one character and check whether it is vowel or consonant.
def check_vowel(char):
    vowel = ["a", "e", "i", "o", "u", "A","E","I","O","U"]
    for i in vowel:
        if char == i:
            return True

    return False


def main():
    char = input("Enter a character: ")
    Ans = check_vowel(char)
    if Ans == True:
        print("Vowel")
    else:
        print("Consonant")

if __name__ == "__main__":
    main()