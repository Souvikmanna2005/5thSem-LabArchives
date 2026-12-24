# MADALINE for XOR

X = [[1, 1], [1, -1], [-1, 1], [-1, -1]]
T = [-1, 1, 1, -1]

w11, w21, b1 = 0.05, 0.2, 0.3
w12, w22, b2 = 0.1, 0.2, 0.15
v1, v2, b3 = 0.5, 0.5, 0.5

alpha = 0.5

def f(z):
    return 1 if z >= 0 else -1

for epoch in range(1, 101):
    error = 0
    print("\nEPOCH:", epoch)

    for i in range(4):
        x1, x2 = X[i]
        t = T[i]

        zin1 = b1 + w11*x1 + w21*x2
        zin2 = b2 + w12*x1 + w22*x2

        z1, z2 = f(zin1), f(zin2)
        y = f(b3 + v1*z1 + v2*z2)

        if y != t:
            error += 1

            if t == 1:
                if abs(zin1) <= abs(zin2):
                    w11 += alpha*(1-zin1)*x1
                    w21 += alpha*(1-zin1)*x2
                    b1 += alpha*(1-zin1)
                else:
                    w12 += alpha*(1-zin2)*x1
                    w22 += alpha*(1-zin2)*x2
                    b2 += alpha*(1-zin2)
            else:
                if zin1 > 0:
                    w11 += alpha*(-1-zin1)*x1
                    w21 += alpha*(-1-zin1)*x2
                    b1 += alpha*(-1-zin1)

                if zin2 > 0:
                    w12 += alpha*(-1-zin2)*x1
                    w22 += alpha*(-1-zin2)*x2
                    b2 += alpha*(-1-zin2)

        print("\nInput:", X[i], "Target:", t, "Output:", y)
        print("Neuron 1: w11 =", round(w11, 6),
              "w21 =", round(w21, 6), "b1 =", round(b1, 6))
        print("Neuron 2: w12 =", round(w12, 6),
              "w22 =", round(w22, 6), "b2 =", round(b2, 6))
        print("Output: v1 =", v1, "v2 =", v2, "b3 =", b3)

    print("\nEpoch Error:", error)

    if error == 0:
        print("Network Converged!")
        break

print("\nFINAL XOR OUTPUT")

for i in range(4):
    x1, x2 = X[i]
    z1 = f(b1 + w11*x1 + w21*x2)
    z2 = f(b2 + w12*x1 + w22*x2)
    y = f(b3 + v1*z1 + v2*z2)

    print(X[i], "Target:", T[i], "Output:", y)