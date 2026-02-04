# import libraries
import numpy as np
import matplotlib.pyplot as plt

#define the vectors
x = np.arange(-2*np.pi,2*np.pi, 0.01)
y = x**2 + np.sin(x)


# plotting
plt.figure(figsize=(10,8))

plt.plot(x,y,linestyle = ":", color = "r")

plt.savefig("figure.png")

plt.show()
