class complex:

    def __init__(self, a, b):

       self.a = a
       self.b = b

    def __str__(self):
        if self.b < 0:
            return"{0}-{1}i" .format (self.a,-self.b)

        return "{0}+{1}i".format(self.a, self.b)

    def __add__(self, other):
        return complex(self.a + other.a, self.b + other.b)

    def __sub__(self, other):
        return complex(self.a - other.a, self.b - other.b)

    def __mul__(self,other):
        return complex(self.a*other.a - self.b*other.b, self.a*other.b + self.b*other.a)

    def __truediv__(self,other):
        denominator = other.a**2 + other.b**2
        return complex((self.a*other.a + self.b*other.b)/denominator,(self.b*other.a - self.a*other.b)/denominator)

    z1 = complex(2, 3)
    z2 = complex(3, -4)
    print(z1+z2)
    print(z1-z2)
    print(z1*z2)
    print(z1/z2)

    