class Calculator:

    # Attribute
    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2

    # Method
    def add(self):
        return self.num1 + self.num2


# ทดลองรันใน Terminal
if __name__ == "__main__":
    calc = Calculator(5, 3)
    print("ผลลัพธ์:", calc.add())