# Netflix Movies & TV Shows Data Analysis

## Overview

This project is an Exploratory Data Analysis (EDA) of a Netflix movies and TV shows dataset using **Python** and **Pandas**.

The objective was to explore the dataset, identify interesting trends, compare different content categories, and practice real-world data analysis using a large dataset instead of small practice examples.

---

## Dataset

- **Source:** Kaggle
- **Files Used:**
  - `titles.csv`
  - `credits.csv`
- **License:** CC0 (Public Domain)

---

## Technologies Used

- Python
- Pandas

---



## Analysis Performed

This project explores several aspects of the dataset, including:

- Movies vs TV Shows comparison
- IMDb rating analysis
- TMDb popularity analysis
- Content trends before and after 2010
- Content certification analysis (PG-13, R, TV-MA)
- Genre analysis
- Director analysis
- Most popular movies
- TV shows with the highest number of seasons
- Runtime vs popularity observations
- Country-wise content distribution
- Most active people in the industry by year

---

## Important Lesson Learned

One of the biggest lessons from this project came from an analysis mistake.

Initially, I merged `titles.csv` and `credits.csv` and calculated title-level statistics such as average IMDb score using the merged dataset.

Later, I realized this produced incorrect results because each title appeared once for every credited person.

### Unit of analysis changed

Before merge

```
1 row = 1 title
```

After merge

```
1 row = 1 title-person relationship
```

Because of this, movie counts and averages became biased.

To correct the analysis:

- `titles.csv` was used for title-level statistics.
- The merged dataset was only used for person-level analysis.

This became one of the most valuable lessons I learned while working on a real-world dataset.

---

## Key Findings

Some interesting observations from the analysis include:

- TV Shows have a higher average IMDb rating than Movies.
- Movies became significantly more popular after 2019 based on average TMDb popularity.
- PG-13 content shows high average popularity despite having fewer titles.
- Among the 25 most popular movies in the dataset, runtimes commonly fall between **90–120 minutes**.
- Different directors consistently appear among the highest-rated and most popular titles.

> These observations are based on this dataset only and should not be interpreted as universal conclusions.

---

## What I Learned

Through this project I practiced:

- Data inspection
- Data cleaning
- GroupBy operations
- Pivot Tables
- Merge
- Filtering
- String operations
- Datetime operations
- Real-world exploratory data analysis
- Validating analysis before trusting results

---

## Future Improvements

Some improvements I plan to make in future versions include:

- Add visualizations using Matplotlib
- Create an interactive dashboard
- Improve statistical analysis
- Perform deeper genre and country analysis
- Refactor the code into reusable functions
## Author

**Memon Azim**

**Memon Azim**
