import numpy as np
import matplotlib.pyplot as plt


x = np.linspace(-6, 6, 400)


def g(x, sigma):
    return (1 / (sigma * np.sqrt(2 * np.pi))) * np.exp(-x**2 / (2 * sigma**2))


sigmas = [1, 1.5, 2]


plt.figure(figsize=(8, 5))
for sigma in sigmas:
    plt.plot(x, g(x, sigma), label=f'σ = {sigma}')

plt.title("Normalized Gaussian Functions for Different σ")
plt.xlabel("x")
plt.ylabel("g(x)")
plt.legend()
plt.grid(True)
plt.show()
