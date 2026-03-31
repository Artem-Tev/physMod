import numpy as np
import matplotlib.pyplot as plt

L_wire = float(input("Введите длину провода (м): "))
d_wire = float(input("Введите диаметр провода (м): "))
Len_cyl = float(input("Введите длину каркаса (м): "))
D_cyl = float(input("Введите диаметр каркаса (м): "))
I = float(input("Введите ток (А): "))

mu0 = 4 * np.pi * 1e-7

N_wire = L_wire / (np.pi * D_cyl)

l_opt = N_wire * d_wire

l_real = min(Len_cyl, l_opt)

N_real = min(N_wire, l_real / d_wire)

l = np.linspace(d_wire, max(Len_cyl, l_opt), 300)

B_values = []

for length in l:
    N_geom = length / d_wire
    N = min(N_wire, N_geom)
    n = N / length
    B = mu0 * n * I
    B_values.append(B)

plt.plot(l, B_values)
plt.axvline(l_real, linestyle="--", label="Реальная длина катушки")
plt.axvline(l_opt, linestyle=":", label="Оптимальная длина")
plt.xlabel("Длина катушки l (м)")
plt.ylabel("Магнитное поле B (Тл)")
plt.title("Зависимость B(l)")
plt.legend()
plt.grid()
plt.show()

S = np.pi * (D_cyl / 2) ** 2

L_ind = mu0 * (N_real**2) * S / l_real

B_max = mu0 * (1 / d_wire) * I

print("Число витков:", int(N_real))
print("Реальная длина катушки:", l_real)
print("Индуктивность катушки:", L_ind, "Гн")
print("Максимальная индукция:", B_max, "Тл")