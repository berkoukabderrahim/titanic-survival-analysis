import pandas as pd
import numpy as np
s = pd.Series ([10,20,30,40], name = "score")
t = pd.DataFrame ({
    "player": ["Hismajesty", "iles", "i miss my aim", "ghzigh"],
    "rank" : ["bronze 3", "silver 2", "silver 2", "bronze 3"],
    "level" : [203, 89 , 103 , 56]
    })
print(s)
print(t[(t["rank"] == "bronze 3") & (  t["level"] < 100)])
t["comp"] = t["level"] > 20
print(t["comp"])
print(t.sort_values("level", ascending=False))
c = t.groupby("player")["level"].sum()
print(c)