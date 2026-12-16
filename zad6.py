import matplotlib.pyplot as plt
from scipy import stats

CDH1 = [3.944, 3.94, 3.94, 3.963, 3.946, 3.961, 3.965, 3.948, 3.922, 3.989, 3.946, 3.941, 3.954, 3.913, 3.745, 3.813, 3.816, 3.385, 3.274, 3.201, 3.015, 2.869, 2.922, 2.763, 2.502, 2.713]
VIM  = [4.344, 4.11, 4.151, 4.24, 4.198, 4.234, 4.254, 4.216, 4.147, 4.279, 4.203, 4.357, 4.309, 4.2, 4.419, 4.401, 4.355, 4.452, 4.442, 4.457, 4.475, 4.447, 4.481, 4.461, 4.472, 4.465]
time = [0.0, 0.0, 0.0, 0.5, 0.5, 0.5, 1.0, 1.0, 1.0, 2.0, 2.0, 4.0, 4.0, 4.0, 8.0, 8.0, 8.0, 16.0, 16.0, 16.0, 24.0, 24.0, 24.0, 72.0, 72.0, 72.0]


plt.scatter(time, CDH1)
plt.xlabel("Czas [h]")
plt.ylabel("Ekspresja CDH1")
plt.show()


plt.scatter(time, VIM)
plt.xlabel("Czas [h]")
plt.ylabel("Ekspresja VIM")
plt.show()


plt.scatter(CDH1, VIM)
plt.xlabel("Ekspresja CDH1")
plt.ylabel("Ekspresja VIM")
plt.show()


s = stats.spearmanr(CDH1, VIM)
print("wsp. korelacji = ", s.statistic)
print("p_value = ", s.pvalue)