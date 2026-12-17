
from NumberTheoryTools import *

def Psi(alpha, beta, gamma):
    delta = val(2, beta + 1) - 1 if alpha % 2 == 0 else 0

    def psi(p):
        return maxpow(p, gamma * (2 ** delta)) * maxpow(p, beta ** (ord(p, beta)) - 1)

    return prod(Fraction(1, psi(p)) for p in prime_factors_of(alpha)[0])


def Phi(k, alpha, beta, gamma):
    fac = int((alpha ** k) * Psi(alpha, beta, gamma))
    primes = prime_factors_of(Fraction(alpha ** k, gamma))[0]
    orders = [ord(p, beta) for p in primes]
    return fac * LCM(orders)


def IntPhi(k, alpha, beta, gamma):
    fac = int((alpha ** k) * Psi(alpha, beta, gamma))
    primes = prime_factors_of(Fraction(alpha ** k, gamma))[0]
    orders = [ord(int(p), beta) for p in primes]
    return (fac * LCM(orders)).numerator

def CollatzChr(a, alpha, beta, gamma):
    if a % beta == 0:
        raise ValueError(a)
    if gamma % alpha == 0:
        if a % alpha == 0:
            return beta * a
        else:
            return 0
    else:
        if a % alpha == 0:
            return 0
        else:
            _ = [(beta ** p)
            for p in range(1, ord(alpha, beta) + 1)
                if ((beta ** p) * a - gamma) % alpha == 0]
            return min(_) if len(_) else 0


def Source1Term(a, k, alpha, beta, gamma):
    phi = IntPhi(1, alpha, beta, gamma)
    cor_a = CollatzChr(a, alpha, beta, gamma) * a
    return (cor_a * beta**(k * phi) - gamma) // alpha

def CollatzIntSource(vec:list, a: int, alpha, beta, gamma):
    phi = IntPhi(1, alpha, beta, gamma)
    pos = True
    real_vec = []
    if a % alpha == 0: raise ValueError()
    for i in vec:
        a = Source1Term(a, i, alpha, beta, gamma)
        j = i
        if a % alpha == 0:
            if pos:
                a = a * beta ** phi + gamma * ((beta ** phi - 1) // alpha)
                j = i + 1
                pos = False
            else:
                b = (a - gamma * ((beta ** phi - 1) // alpha))
                if b % (beta ** phi) == 0:
                    j = i
                    while b % (beta ** phi) == 0:
                        b //= (beta ** phi)
                        j -= 1
                    a = b
                    pos = True
                else:
                    a = a * beta ** phi + gamma * ((beta ** phi - 1) // alpha)
                    j = i + 1
        real_vec.append(j)
    return a, real_vec


def CollatzSource(vec:list, a: int, alpha, beta, gamma):
    n = len(vec)
    cal_A = 0
    frak_a = 0
    for i in range(0, n):
        frak_a += Fraction((beta**cal_A), (alpha**i))
        cal_A += vec[i]
    N = Fraction((beta**cal_A), (alpha**len(vec))) * a - Fraction(gamma, alpha) * frak_a
    return N

if __name__ == '__main__':
    v = [3, 4, 5, 7, 7]
    print(CollatzIntSource(v, 11, 3, 2, 1))
    v = [3, 4, 6, 7, 8]
    print(CollatzIntSource(v, 11, 3, 2, 1))
    v = [3, 4, 6, 7, 5]
    print(CollatzIntSource(v, 11, 3, 2, 1))
