import matplotlib.pyplot as plt
import numpy as np
x_min = float(input("введите min")) # левая граница
x_max = float(input("Введите max")) # правая граница
if x_min >= x_max:
    print("Ошибка")
else:
 x = np.arange(x_min, x_max, 0.1) # точки с шагом 0.1
y = x * np.sin(x) #  вычисление функции
plt.plot(x, y) # построение кривой
plt.grid(True) # # включить сетку
plt.show()# показать график