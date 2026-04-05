import numpy as np
import scipy.signal as signal
import matplotlib.pyplot as plt

t = np.linspace(0, 10, 500)

y_imp_analityczna = np.exp(-t) - np.exp(-2 * t)

y_skok_analityczna = 0.5 - np.exp(-t) + 0.5 * np.exp(-2 * t)

licznik = [1]
mianownik = [1, 3, 2]
uklad = signal.TransferFunction(licznik, mianownik)

t_imp_num, y_imp_num = signal.impulse(uklad, T=t)
t_skok_num, y_skok_num = signal.step(uklad, T=t)

plt.style.use('seaborn-v0_8-whitegrid')
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

ax1.plot(t, y_imp_analityczna, 'b-', linewidth=3, label='Metoda analityczna')
ax1.plot(t_imp_num, y_imp_num, 'r--', linewidth=2, label='Symulacja komputerowa')
ax1.set_title('Odpowiedź impulsowa układu $y_{imp}(t)$', fontsize=14)
ax1.set_xlabel('Czas t [s]', fontsize=12)
ax1.set_ylabel('Amplituda', fontsize=12)
ax1.legend(fontsize=11)
ax1.grid(True, linestyle=':', color='gray')

ax2.plot(t, y_skok_analityczna, 'b-', linewidth=3, label='Metoda analityczna')
ax2.plot(t_skok_num, y_skok_num, 'r--', linewidth=2, label='Symulacja komputerowa')
ax2.set_title('Odpowiedź skokowa układu $y_{sk}(t)$', fontsize=14)
ax2.set_xlabel('Czas t [s]', fontsize=12)
ax2.set_ylabel('Amplituda', fontsize=12)
ax2.legend(fontsize=11)
ax2.grid(True, linestyle=':', color='gray')

plt.tight_layout()
plt.show()