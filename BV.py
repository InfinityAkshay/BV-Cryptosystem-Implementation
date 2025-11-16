import numpy as np
import random
from math import *

from PolyRing import Polynomial
from Zq import Zq


class BV:

  def __init__(self, k, q, r, t):
    self.q = q
    self.t = t
    self.r = r

    self.n = 1 << (round(log(k, 2)) - 1)

    coeffs = [1] + [0] * (self.n - 1) + [1]
    coeffs_q = [Zq(coeff, q) for coeff in coeffs]
    self.fq = Polynomial(Zq, coeffs_q)

    coeffs_t = [Zq(coeff, t) for coeff in coeffs]
    self.ft = Polynomial(Zq, coeffs_t)


  def discrete_gaussian(self):
    coefficients = abs(np.random.normal(0, self.r, self.n))
    while (abs(coefficients).max() >= 3*self.r):
      coefficients = abs(np.random.normal(0, self.r, self.n))
    coefficients = [round(x) for x in coefficients]
    coefficients = [Zq(value, self.q) for value in coefficients]

    poly = Polynomial(Zq, coefficients)
    return poly

  def discrete_uniform(self):
    coefficients = [random.randint(0, self.q - 1) for _ in range(self.n)]
    coefficients = [Zq(value, self.q) for value in coefficients]

    poly = Polynomial(Zq, coefficients)
    return poly

  def generate_key(self):
    s = self.discrete_gaussian()
    return s

  def error_gen(self):
    e = self.discrete_gaussian()
    return e


  def encrypt(self, m, key):
    # key = key.vals[1]
    # Convert from Rt to Rq
    coeffs = m.coefficients
    coeffs = [x.value for x in coeffs]
    coeffs = [Zq(x, self.q) for x in coeffs]
    poly = Polynomial(Zq, coeffs)

    # Find ci in Rq
    coeffs = [Zq(self.t, self.q)]
    t = Polynomial(Zq, coeffs)

    a = self.discrete_uniform()
    b = a * key + t * self.error_gen()

    c = [b + poly, a.zero() - a]

    c = Polynomial(Polynomial, c)
    return c

  def decrypt(self, c, key):
    poly = c.eval(key)
    coeffs = [x.value for x in poly.coefficients]
    coeffs = [Zq(x, self.t) for x in coeffs]
    poly = Polynomial(Zq, coeffs)
    return poly
