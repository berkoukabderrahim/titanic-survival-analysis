# Titanic Survival Analysis

Exploratory data analysis of the Titanic passenger dataset using Python, Pandas, Seaborn and Matplotlib. The goal is to find out which passenger characteristics were linked to survival.

## Questions

1. Did women have a higher survival rate than men?
2. Did passenger class affect survival?
3. Were children more likely to survive than adults?

## Dataset

`train.csv` contains 891 passengers with these columns: `PassengerId`, `Survived`, `Pclass`, `Name`, `Sex`, `Age`, `SibSp`, `Parch`, `Ticket`, `Fare`, `Cabin`, `Embarked`.

It appears to be the training file from the [Kaggle Titanic competition](https://www.kaggle.com/c/titanic). Please check Kaggle's terms before reusing it.

## What the script does

`Titanic.py` runs these steps in order:

1. Loads `train.csv` and prints summary statistics.
2. Calculates survival rate by sex, by class, and by class and sex together.
3. Plots passenger counts per class and survival by class and sex.
4. Fills missing `Age` values with the median.
5. Groups passengers into `Child` (under 18), `Adult` (18 to 59) and `Senior` (60+), then calculates survival rate for each group.
6. Plots the age distribution.
7. Ranks passengers by `Fare`.
8. Saves the processed data to `titanic_clean.csv`.

## Findings

| Question | Result |
|---|---|
| Sex | About 74% of women survived, compared with about 19% of men |
| Class | About 63% of first class survived, 47% of second class, and 24% of third class |
| Age | _Add your age-group rates here after running the script_ |

**Takeaway:** sex and class were both strongly linked to survival. Women in first and second class had the highest rates, and men in third class had the lowest.

> Correlation is not causation. These are patterns in the data, and age, fare and class are related to each other.

<!-- Add your charts here once saved, for example:
![Survival by class and sex](images/survival_by_class_sex.png)
-->

## How to run

```bash
pip install pandas seaborn matplotlib
python Titanic.py
```

Run it from the folder that contains `train.csv`.

## Limitations

- About 20% of `Age` values are missing. They were filled with the median, which pulls many passengers toward the middle age group.
- `Cabin` and `Embarked` have missing values that are not handled yet.
- Only descriptive statistics are used. There is no statistical testing or predictive model.

## Next steps

- Handle `Embarked` and `Cabin`, or drop them with a reason.
- Add features such as family size and title extracted from `Name`.
- Save charts as images and add them to this README.
- Try a simple model (for example logistic regression) to measure which factors matter most.

## Tools

Python, Pandas, Seaborn, Matplotlib
