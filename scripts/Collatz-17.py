import math
import random
import numpy as np
import matplotlib.pyplot as plt
from CollatzSourceValue import *

alpha, beta, gamma = 3, 2, 1

PHI = IntPhi(1, alpha, beta, gamma)

def h(v: list, a, M):
    b, v = CollatzIntSource(v, a, alpha, beta, gamma)
    if b < 0: return 0
    c = Fraction(alpha*M + gamma, b)
    if c < 1: return 0
    _log = math.log(c, beta)
    return _log / PHI, v


if __name__ == '__main__':
    v = [3, 4, 5, 7, 8]
    print(h(v, 11, int(1e75)))
