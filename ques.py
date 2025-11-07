
import random

def create(n=2, maxVarVal=13):
    """creates a system of linear equations in two variables (with two exquations)"""
    x, y = random.choices([*range(0, maxVarVal+1)], k=n, weights=[1]+[3]*maxVarVal)

    print(x, y)

    a1, b1 = random.choices([*range(0, int(maxVarVal*3/2)+1)], k=n, weights=[1]+[3]*int(maxVarVal*3/2))

    a2, b2 = random.choices([*range(0, int(maxVarVal*3/2)+1)], k=n, weights=[1]+[3]*int(maxVarVal*3/2))

    r1, r2 = a1*x + b1*y, a2*x + b2*y

    print(a1, b1)
    print(a2, b2)

    print("solve the following:")
    print("\t{}x + {}y = {}".format(a1, b1, r1))
    print("\t{}x + {}y = {}".format(a2, b2, r2))

    return [(a1, b1, r1), (a2, b2, r2)], [x, y]


if __name__ == "__main__":
    create()

