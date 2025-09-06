import matplotlib.pyplot as plt, numpy as np

theta = np.linspace(0, 2*np.pi, 1000)
r = np.linspace(0, 4, 1000)
x = r*np.cos(theta)+0.5*np.sin(8*theta)
y = r*np.sin(theta)+0.5*np.sin(8*theta)
plt.scatter(x, y, c=theta, cmap="cool", s=3)
plt.axis("equal")
plt.show()