class Sum:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def calculate(self):
        return self.a + self.b

num = Sum(1, 2)

result = num.calculate()

print(result) # 3