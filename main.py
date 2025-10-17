def is_triangle(a, b, c):
    if (a + b > c) and (a + c > b) and (b + c > a):
        return True
    return False


def main():
    # Lê os lados do triângulo
    side_1 = int(input("Enter side 1: "))
    side_2 = int(input("Enter side 2: "))
    side_3 = int(input("Enter side 3: "))

    # Verifica se é um triângulo
    if is_triangle(side_1, side_2, side_3):
        print("This is a triangle.")
    else:
        print("This is not a triangle.")


if __name__ == "__main__":
    main()
