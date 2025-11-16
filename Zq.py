class Zq:

  def __init__(self, value, q):
    self.value = value % q
    # if (self.value > q / 2): 
    #   self.value -= q
    self.q = q

  def __repr__(self):
    return str(self.value)

  def __add__(self, other):
    return Zq((self.value + other.value), self.q)

  def __sub__(self, other):
    return Zq((self.value - other.value), self.q)

  def __mul__(self, other):
    return Zq(self.value * other.value, self.q)

  def __truediv__(self, other):
    inverse = pow(other.value, -1, self.q)
    return Zq(self.value * inverse, self.q)

  def isZero(self):
    return self.value == 0

  def zero(self):
    return Zq(0, self.q)
