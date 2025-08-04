def summ(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul (a, b):
    return a * b

def div (a, b):
    if b ==0:
        return "На ноль делить нельзя"
    return a / b

def pow(a, b):
    return a ** b

def main():
    while input("Чтобы выйти введите q, чтобы продолжить нажмите enter ") != "q":
        a = int(input("Введите число 1 "))
        b = int(input("Введите чило 2 "))
        c = input("Введите знак операции: +, -, *, /, ^ ")

        if c == "+":
            print(summ(a, b))
        elif c == "-":
            print(summ(a, b))
        elif c == "*":
            print(mul(a, b))
        elif c == "/":
            print(div(a, b))
        elif c == "^":
            print(pow(a, b))
        else:
            print("неверый тип операции, попробуёте ещё раз ")

if __name__ == "__main__":
    main()
