from math import sin

import matplotlib.pyplot as plt


x = [y*0.2 for y in range(0, 100)]
y = [sin(i) for i in x]

plt.plot(x, y, marker="o", label="y = sin(x)")
plt.title("Basic Matplotlib Example")
plt.xlabel("X values")
plt.ylabel("Y values")
plt.grid(True)
plt.legend()
plt.show()