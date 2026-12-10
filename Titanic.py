import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("train.csv")
df.info()
print(df.describe())
#showing the rate of surviving by their sex
sex_rate = df.groupby("Sex")["Survived"].mean()
print(sex_rate)
#a bar chart for it :
sns.barplot(x="Pclass", y="Survived", hue="Sex", data=df)
plt.title("Survival rate by class and sex")
plt.savefig("survival_by_class_sex.png", dpi=150, bbox_inches="tight")
plt.show()

#showing the rate of surviving by their Pclass
pclass_rate = df.groupby("Pclass")["Survived"].mean()
print(pclass_rate)
sns.countplot(x="Pclass", data=df)
plt.title("The number of passengers for each class")
plt.savefig("passengers_by_class.png", dpi=150, bbox_inches="tight")
plt.show()


#showing the rate of surviving by AgeGroup
def Ageclass(x) :
    if x < 18 :
        return "Child"
    elif x < 60 :
        return "Adult"
    else :
        return "Senior"

#you can also use this code
#df["AgeGroup"] = pd.cut(
    #df["Age"],
    #bins=[0, 12, 59, 120],
    #labels=["child", "adult", "senior"]

df["Age"] = df["Age"].fillna(df["Age"].median())
df["AgeGroup"] = df["Age"].apply(Ageclass)
print(df["AgeGroup"].value_counts())
print(df.groupby("AgeGroup")["Survived"].mean())
sns.histplot(df["Age"].dropna(), bins=15, kde=True)
plt.title("Histogram of Age")
plt.savefig("age_histogram.png", dpi=150, bbox_inches="tight")
plt.show()


#ranking up the passengers by their Fare
f= df.sort_values("Fare", ascending=False)
print(f)
print(df.groupby(["Pclass", "Sex"])["Survived"].mean())
df.to_csv("titanic_clean.csv", index=False)

