from Zq import Zq


class Polynomial:

  def __init__(self, ring, coefficients):
    # Remove leading zeros
    self.ring = ring
    while coefficients and coefficients[-1].isZero():
      coefficients.pop()
    self.coefficients = coefficients

  def __repr__(self):
    return "Polynomial(" + str(self.coefficients) + ")"

  def __add__(self, other):
    # Pad the shorter polynomial with zeros to match the length
    len_self = len(self.coefficients)
    len_other = len(other.coefficients)
    self_coeff = self.coefficients
    other_coeff = other.coefficients
    if len_self > len_other:
      other_coeff = other_coeff+[self.coefficients[0].zero()] * (len_self - len_other)
    elif len_self < len_other:
      self_coeff = self_coeff+[other.coefficients[0].zero()] * (len_other - len_self)

    # Perform the addition
    result_coeffs = [
        a + b for a, b in zip(self_coeff, other_coeff)
    ]
    return Polynomial(self.ring, result_coeffs)

  def __sub__(self, other):
    # Pad the shorter polynomial with zeros to match the length
    len_self = len(self.coefficients)
    len_other = len(other.coefficients)
    self_coeff = self.coefficients
    other_coeff = other.coefficients
    if len_self > len_other:
      other_coeff = other_coeff+[self.coefficients[0].zero()] * (len_self - len_other)
    elif len_self < len_other:
      self_coeff = self_coeff+[other.coefficients[0].zero()] * (len_other - len_self)

    # Perform the subtraction
    result_coeffs = [
        a - b for a, b in zip(self_coeff, other_coeff)
    ]
    return Polynomial(self.ring, result_coeffs)

  def __mul__(self, other):
    len_self = len(self.coefficients)
    len_other = len(other.coefficients)

    if len_self == 0 or len_other == 0: return self.zero()

    result_coeffs = [self.coefficients[0].zero()] * (len_self + len_other - 1)
    for i in range(len_self):
      for j in range(len_other):
        result_coeffs[i + j] += self.coefficients[i] * other.coefficients[j]
    return Polynomial(self.ring, result_coeffs)

  def isZero(self):
    return self.coefficients == []

  def zero(self):
    return Polynomial(self.ring, [])

  def __floordiv__(self, other):
    if len(self.coefficients) < len(other.coefficients):
      return self.zero()
    elif len(self.coefficients) == len(other.coefficients):
      factor = self.coefficients[-1] / other.coefficients[-1]
      factor_poly = Polynomial(self.ring, [factor])
      return factor_poly
    else:
      factor = self.coefficients[-1] / other.coefficients[-1]
      quotient = [self.coefficients[0].zero()] * (
          len(self.coefficients) - len(other.coefficients)) + [factor]
      quotient_poly = Polynomial(self.ring, quotient)
      return quotient_poly + (self - quotient_poly * other) // other

  def __mod__(self, other):
    a = self
    b = (self // other) * other
    return a-b

  def eval(self, x):
    if (len(self.coefficients) == 0):
      return x.zero()
    else:
      val = self.coefficients[0]
      y = x
      for i in range(1, len(self.coefficients)):
        val += self.coefficients[i] * y
        y = y * x
      return val

