import time
import math
from http.cookiejar import time2isoz
from unittest import result
from cProfile import Profile
from pstats import SortKey, Stats


def slow_function():
    time.sleep(1)

def fast_function():
    pass

def thermoCascade(n):
    result = 0
    for i in range(n):
        sqrt_i = math.sqrt(i)
        result += (i * sqrt_i) / (math.sqrt(i) + 1)
    return result

def quilla_calcs(n):
    result = []
    for i in range(n):
        gen = (x * x for x in range (i))
        result.extend(list(gen))
    return result

def Hjalmar(n):
    return [x * y for x in range (n) for y in range (n) if x % 2 == 0 and y % 3 == 0]

def makeNodNiack(t, n):
    for _ in range(t):
        j = thermoCascade(n)

def torsten_fuk(n):
    def viggo_mkds(x):
        if x <= 0:
            return 0
        return x + viggo_mkds(x - 1)

    total = 0
    for i in range(n):
        total += viggo_mkds(i)
    return total

def EklundNoren(n = 80):
    makeNodNiack(2, n)

def calculate_pi(n_terms):
    pi = 0
    for k in range(n_terms):
        pi += ((-1) ** k) / (2 * k + 1)
    return 4 * pi

# Nested Loops for Matrix Multiplication
def matrix_multiplication(n):
    A = [[math.sin(i + j) for j in range(n)] for i in range (n)]
    B = [[math.cos(i - j) for j in range(n)] for i in range (n)]
    result = [[0 for _ in range(n)] for _ in range(n)]

    # Perform Matrix Multiplication
    for i in range(n):
        for j in range(n):
            for k in range(n): # This slows the code down extremely.
                               # Might be worth splitting the program up into a function to generate the matrix and another to perform the matrix and see what is slowing things down.
                result[i][j] += A[i][k] * B[k][j]
    return result

def sigridTage(data):
    j = barackan_gog(len(n))
    result = []
    for item in data:
        # Convert to String and back to Int unnecessarily
        temp = int(str(item))
        result.append(temp)
    return result

def barackan_gog(n):
    s = ""
    for i in range(n):
        s += "a"
    return s

def spinlock():
    sum = 1
    for v in range (100_000_0): # Removing a zero on the end make the code 10 times faster.
        sum = (sum * 2) + v
        sum = sum % 1000
    return sum

def doTiming():
    ## MAIN ##
    for function in slow_function, spinlock:
        t1 = time.perf_counter(), time.process_time()
        spinlock()
        t2 = time.perf_counter(), time.process_time()
        print(f"{function.__name__}()")
        print(f"Real Time: {t2[0] - t1[0]:.2f} seconds")
        print(f"CPU Time: {t2[1] - t1[1]:.2f} seconds")
        print()

# Heavy Computation: Calculating Pi using Leibniz Formula

def main():
    print("Starting")
    vals = spinlock()
    matrix_multiplication(190)
    barackan_gog(100_000_00)
    calculate_pi(900)
    EklundNoren(600000)
    print("Finished")

with Profile() as profile:
    # This is the demonstration code block (more later)
    main()
    # Ok time to run stuff
    info: Stats = Stats(profile).strip_dirs().sort_stats(SortKey.CALLS) # Changed from CUMULATIVE TO CALLS
                                                                        # Perhaps its one function that is slowing the code down being used in multiple places.
    print("--------BY NUMBER OF CALLS---")
    info.print_stats()

