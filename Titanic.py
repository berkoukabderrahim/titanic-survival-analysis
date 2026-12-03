import pandas as pd


df = pd.read_csv("train.csv")
df.info()
print(df.describe())
#showing the rate of surviving by their sex
sex_rate = df.groupby("Sex")["Survived"].mean()
print(sex_rate)

#showing the rate of surviving by their Pclass
pclass_rate = df.groupby("Pclass")["Survived"].mean()
print(pclass_rate)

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
    df["Age"],
    bins=[0, 12, 59, 120],
    labels=["child", "adult", "senior"]

df["Age"] = df["Age"].fillna(df["Age"].median())
df["AgeGroup"] = df["Age"].apply(Ageclass)
print(df["AgeGroup"].value_counts())
print(df.groupby("AgeGroup")["Survived"].mean())

#ranking up the passengers by their Fare
f= df.sort_values("Fare", ascending=False)
print(f)
print(df.groupby(["Pclass", "Sex"])["Survived"].mean())