import random
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import quad


def f(x):
    return x ** 2


a = 0
b = 2

# Побудова графіка

x = np.linspace(-0.5, 2.5, 400)
y = f(x)

fig, ax = plt.subplots()

ax.plot(x, y, 'r', linewidth=2)

ix = np.linspace(a, b)
iy = f(ix)

ax.fill_between(ix, iy, color='gray', alpha=0.3)

ax.set_xlim([x[0], x[-1]])
ax.set_ylim([0, max(y) + 0.1])

ax.axvline(x=a, color='gray', linestyle='--')
ax.axvline(x=b, color='gray', linestyle='--')

ax.set_title("Integral of x^2")

plt.grid()
plt.show()


# Monte Carlo

N = 100000

inside = 0

for _ in range(N):
    x_rand = random.uniform(a, b)
    y_rand = random.uniform(0, f(b))

    if y_rand <= f(x_rand):
        inside += 1

rectangle_area = (b - a) * f(b)

monte_carlo_area = rectangle_area * inside / N

print(f"Monte Carlo Integral: {monte_carlo_area}")


# SciPy Quad

result, error = quad(f, a, b)

print(f"Quad Integral: {result}")
print(f"Estimated error: {error}")