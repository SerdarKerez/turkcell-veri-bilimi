import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from pandas.api.types import CategoricalDtype

# Veri Seti & İlk Adımlar
diamonds = sns.load_dataset("diamonds")
tips = sns.load_dataset("tips")
iris = sns.load_dataset("iris")
planets = sns.load_dataset("planets")
flights = sns.load_dataset("flights")

diamonds["cut"] = diamonds["cut"].astype("category")  # object -> category
diamonds["cut"] = diamonds["cut"].astype(CategoricalDtype(categories=["Fair", "Good", "Very Good", "Premium", "Ideal"], ordered=True))  # ordinal

num_df = diamonds.select_dtypes(include=["float64", "int64"])  # sayısal
cat_df = diamonds.select_dtypes(include=["object", "category"])  # kategorik

planets_clean = planets.copy()
planets_clean["orbital_period"] = planets_clean["orbital_period"].fillna(0)  # tek kolon doldurma

tips_clean = tips.copy()
tips_clean["total_bill"] = tips_clean["total_bill"].fillna(tips_clean["total_bill"].mean())  # ortalama ile doldurma

# Sütun Grafik (Bar Plot)
ax = (diamonds["cut"].value_counts().plot.barh())  # yatay bar + zincirleme
ax.set_title("Cut Frekansları")
plt.show()

sns.barplot(x="cut", y="price", hue="color", data=diamonds)  # hue alt grup
plt.show()

sns.catplot(x="cut", y="price", data=diamonds, kind="bar")  # kategori bazlı
plt.show()

# Histogram ve Yoğunluk Grafikleri
g = sns.FacetGrid(diamonds, hue="cut", height=5, xlim=(0, 10000))  # taşıyıcı grid
g.map(sns.kdeplot, "price", fill=True).add_legend()  # renkler hue'ya göre
plt.show()

# Kutu Grafik (Box Plot)
sns.boxplot(x="day", y="total_bill", data=tips)  # outlier silinmez
plt.show()

# Violin Grafik
sns.violinplot(x="day", y="total_bill", data=tips)  # dağılım + çeyreklik
plt.show()

# Korelasyon Grafikleri
sns.pairplot(iris[["sepal_length", "sepal_width", "petal_length", "petal_width"]])  # sayısal matris
plt.show()

sns.lmplot(x="total_bill", y="tip", hue="smoker", data=tips)  # doğrusal uyum
plt.show()

# Isı Haritası (Heat Map)
sns.heatmap(iris.select_dtypes(include="number").corr(), annot=True, cmap="coolwarm")
plt.show()

# Çizgi Grafik
sns.lineplot(data=tips, x="size", y="total_bill", hue="smoker")
plt.show()

# Basit Zaman Serisi Grafiği
sns.lineplot(data=flights, x="year", y="passengers")
plt.show()