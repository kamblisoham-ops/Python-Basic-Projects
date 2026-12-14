class complex:
    def __init__(self , a):
        self.a = a

    def __add__(self, other):
        return self.a + other.a
    def __mul__(self, other):
        return self.a * other.a 

o = complex(20)
b = complex(30)
print(o +b)
print(o*b)