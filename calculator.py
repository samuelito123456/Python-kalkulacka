def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Chyba: Delenie nulou!"

def calculator():
    print("Vyberte operáciu:")
    print("1. Sčítanie")
    print("2. Odčítanie")
    print("3. Násobenie")
    print("4. Delenie")

    choice = input("Zadajte číslo operácie (1/2/3/4): ")

    if choice in ['1', '2', '3', '4']:
        num1 = float(input("Zadajte prvé číslo: "))
        num2 = float(input("Zadajte druhé číslo: "))

        if choice == '1':
            print(f"{num1} + {num2} = {add(num1, num2)}")
        elif choice == '2':
            print(f"{num1} - {num2} = {subtract(num1, num2)}")
        elif choice == '3':
            print(f"{num1} * {num2} = {multiply(num1, num2)}")
        elif choice == '4':
            print(f"{num1} / {num2} = {divide(num1, num2)}")
    else:
        print("Neplatná voľba!")

if __name__ == "__main__":
    calculator()

