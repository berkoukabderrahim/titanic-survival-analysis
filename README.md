# Titanic Survival Analysis

Exploratory data analysis of the Titanic dataset using Python (pandas, seaborn, matplotlib). The goal is to find which passengers were most likely to survive.

## Dataset

[Titanic - Machine Learning from Disaster](https://www.kaggle.com/competitions/titanic/data) (Kaggle), `train.csv`: 891 passengers, 12 columns (Survived, Pclass, Sex, Age, Fare, ...).

## What I did

- Inspected the data with `info()` and `describe()`
- Filled missing `Age` values with the median
- Created an `AgeGroup` column with a custom function and `apply()`:
  Child (under 18), Adult (18-59), Senior (60+)
- Computed survival rates with `groupby()` by sex, class, age group, and class + sex together
- Ranked passengers by fare
- Visualized the results with seaborn
- Saved the cleaned data to `titanic_clean.csv`

## Key findings

- **Sex:** women survived at ~74%, men at ~19%.
- **Class:** survival fell with class: ~63% (1st), ~47% (2nd), ~24% (3rd).
- **Sex mattered more than class:** 3rd-class women (~50%) survived more often than 1st-class men (~37%).
- Class still mattered within each sex: ~97% of 1st-class women survived, versus ~14% of 3rd-class men.

## Charts

![Survival rate by class and sex](survival_by_class_sex.png)
![Passengers per class](passengers_by_class.png)
![Age distribution](age_histogram.png)

## How to run

```bash
pip install pandas seaborn matplotlib
```

Download `train.csv` from Kaggle, put it in the same folder as the script, then run:

```bash
python Titanic.py
```

## Notes

- Filling missing ages with the median puts all 177 passengers with unknown age into the "Adult" group, which slightly lowers that group's survival rate. Cleaning choices change results.
- Age groups are my own choice of cutoffs; other definitions give slightly different rates.

## Next steps

- Handle `Embarked` and `Cabin` missing values
- Build a prediction model with scikit-learn

## Tools

Python, pandas, numpy, seaborn, matplotlib
