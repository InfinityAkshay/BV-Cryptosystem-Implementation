from BV import BV
from PolyRing import Polynomial
from Zq import Zq

q = 13_845_928_166_514_417_696_797
t=1117
k = 100
r = 8.0

system = BV(k, q, r, t)
key = system.generate_key()

def convert(m):
  m = [Zq(x, t) for x in m]
  m = Polynomial(Zq, m)
  return m


print("m")
m1 = convert([1, 0, 0, 1, 5, 185])
m2 = convert([1, 1, 0, 1, 86, 201])
sum_m = m1 + m2
prod_m = m1 * m2 * m1 * m2
print(m1)
print(m2)
print(sum_m)
print(prod_m)

c1 = system.encrypt(m1, key)
c2 = system.encrypt(m2, key)
sum_c = c1 + c2
prod_c = c1 * c1 * c2 * c2


print("\nd")
d1 = system.decrypt(c1, key)
d2 = system.decrypt(c2, key)
sum_d = system.decrypt(sum_c, key)
prod_d = system.decrypt(prod_c, key)
print(d1)
print(d2)
print(sum_d)
print(prod_d)

