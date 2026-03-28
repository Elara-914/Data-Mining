import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-10, 10)
y = np.sin(x)

plt.subplot(231)
plt.plot(x, y, color='r')

plt.subplot(236)
plt.plot(x, y, color='b')

plt.show()