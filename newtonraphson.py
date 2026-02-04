import math

# ============================================================
# Numerical Methods and Optimization Toolkit
# Author      : Jay Kitui
# Institution : Multimedia University of Kenya
# ============================================================


# ---------------- BISECTION METHOD ----------------
def create_polynomial():
    degree = int(input("Enter degree of polynomial: "))
    coeffs = []
    for i in range(degree + 1):
        coeffs.append(float(input(f"Coefficient of x^{degree - i}: ")))

    def f(x):
        return sum(coeffs[i] * x ** (degree - i) for i in range(degree + 1))

    return f


def bisection_method():
    f = create_polynomial()
    a = float(input("Enter lower bound a: "))
    b = float(input("Enter upper bound b: "))
    tol = float(input("Enter tolerance: "))
    max_iter = int(input("Enter maximum iterations: "))

    if f(a) * f(b) >= 0:
        print("Invalid interval: f(a) and f(b) must have opposite signs.")
        return

    for i in range(max_iter):
        c = (a + b) / 2
        if abs(f(c)) < tol or abs(b - a) < tol:
            print(f"Root found: {c:.6f} after {i+1} iterations")
            return

        if f(a) * f(c) < 0:
            b = c
        else:
            a = c

    print(f"Approximate root after max iterations: {c:.6f}")


# ---------------- FIXED POINT ITERATION ----------------
def f_iteration(x):
    return x * math.exp(x) - 1


def g_iteration(x):
    return math.exp(-x)


def fixed_point_iteration():
    x0 = float(input("Enter initial guess: "))
    tol = float(input("Enter tolerance: "))
    max_iter = int(input("Enter maximum iterations: "))

    for i in range(max_iter):
        x1 = g_iteration(x0)
        print(f"Iteration {i+1}: x = {x1:.6f}, f(x) = {f_iteration(x1):.6f}")

        if abs(f_iteration(x1)) < tol:
            print(f"Root found: {x1:.6f}")
            return
        x0 = x1

    print("Method did not converge.")


# ---------------- NEWTON-RAPHSON METHOD ----------------
def f_newton(x):
    return 3 * x**2 - 10 * x + 8


def df_newton(x):
    return 6 * x - 10


def newton_raphson():
    x = float(input("Enter initial guess: "))
    tol = float(input("Enter tolerance: "))

    while True:
        h = f_newton(x) / df_newton(x)
        x -= h
        print(f"x = {x:.6f}")
        if abs(h) < tol:
            break

    print(f"Root found: {x:.6f}")


# ---------------- EULER METHOD ----------------
def f_euler(x, y):
    return x + y


def euler_method():
    x0 = float(input("Enter x0: "))
    y0 = float(input("Enter y0: "))
    xn = float(input("Enter xn: "))
    n = int(input("Enter number of steps: "))

    h = (xn - x0) / n
    print("x\t\ty")
    for _ in range(n):
        y0 += h * f_euler(x0, y0)
        x0 += h
        print(f"{x0:.6f}\t{y0:.6f}")

    print(f"Approximate solution at x={xn}: y={y0:.6f}")


# ---------------- RUNGE-KUTTA 4TH ORDER ----------------
def f_rk(x, y):
    return 3 * x + y / 2


def runge_kutta():
    x0 = float(input("Enter x0: "))
    y0 = float(input("Enter y0: "))
    xn = float(input("Enter xn: "))
    h = float(input("Enter step size h: "))

    n = int((xn - x0) / h)
    for _ in range(n):
        k1 = h * f_rk(x0, y0)
        k2 = h * f_rk(x0 + h/2, y0 + k1/2)
        k3 = h * f_rk(x0 + h/2, y0 + k2/2)
        k4 = h * f_rk(x0 + h, y0 + k3)
        y0 += (k1 + 2*k2 + 2*k3 + k4) / 6
        x0 += h

    print(f"Approximate solution at x={xn}: y={y0:.6f}")


# ---------------- MAIN MENU ----------------
def main_menu():
    while True:
        print("\nNUMERICAL METHODS TOOLKIT")
        print("1. Bisection Method")
        print("2. Fixed Point Iteration")
        print("3. Newton-Raphson Method")
        print("4. Euler Method")
        print("5. Runge-Kutta 4th Order")
        print("6. Exit")

        choice = input("Select a method (1-6): ")

        if choice == "1":
            bisection_method()
        elif choice == "2":
            fixed_point_iteration()
        elif choice == "3":
            newton_raphson()
        elif choice == "4":
            euler_method()
        elif choice == "5":
            runge_kutta()
        elif choice == "6":
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Try again.")


# ---------------- PROGRAM ENTRY POINT ----------------
if __name__ == "__main__":
    main_menu()
