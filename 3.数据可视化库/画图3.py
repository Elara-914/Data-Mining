import matplotlib.pyplot as plt

fig = plt.figure()
ax = fig.add_axes([0, 0, 1, 1])

x = ["软工20", "软工21", "软工22"]
y = [100, 200, 300]

ax.bar(x, y)
# bar：柱形图
plt.show()