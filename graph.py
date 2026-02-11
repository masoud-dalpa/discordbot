import matplotlib.pyplot as plt
import numpy as np

x = ["apples", "bananas", "org", "peach"]
y = [400, 200, 250, 100]

plt.bar(x, y, width=0.5, color="brown")
plt.show()

x2 = np.array(["ram", "rom", "gpu", "cpu", "mother board"])
y2 = np.array([35, 20, 25, 35, 40])
myExplode = [0, 0.1, 0, 0, 0]
myColor = ["blue", "r", "gold", "green", "pink"]

plt.pie(y2, labels=x2, colors=myColor,  explode=myExplode, shadow=True)
plt.legend(title="My Fruits", loc="lower left")
plt.show()

# create two pie charts one nesting the other one.
x3 = np.array(["lenovo", "asus", "hp", "apple", "samsung", "others"])
y3 = np.array([18, 10, 26, 7, 2, 12])
myexplode = [0, 0.5, 0, 0, 0, 0]
mycolor = ["blue", "r", "orange", "green", "pink", "black"]

x4 = np.array(["iphone", "samsung", "oneplus", "mi", "vivo", "others"])
y4 = np.array([11, 14, 5, 13, 20, 17])
mycolor1 = ["blue", "lime", "gold", "green", "pink", "black"]

plt.figure()

plt.pie(y3, labels=x3, radius=1, colors=mycolor, explode=myexplode,
        shadow=True, wedgeprops=dict(width=0.3))
plt.pie(y4, labels=x4, radius=0.6, colors=mycolor1,
        shadow=True, wedgeprops=dict(width=0.3))
plt.legend(y3, title="Outer:Laptop market share in India.| Inner:Smartphone market share in India. ", loc="lower left")
plt.show()
