import matplotlib.pyplot as plt
# x = [1, 2, 3, 4, 5]
# y = [1, 8, 20, 60, 125]
# plt.plot(x,y)

x = []
for i in range(1, 101, 1):
    x.append(i)
print(x)
y = []
for i in range(1, 101, 1):
    ret = i * i
    y.append(ret)
print(y)
plt.plot(x, y, "-.", color="g")
z = []
for i in range(1, 101, 1):
    z.append(i*i*i)
print(z)
plt.plot(x, z, ".", color="b")
plt.show()