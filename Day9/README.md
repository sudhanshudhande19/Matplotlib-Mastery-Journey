<div align="center">

![Day 9 Banner](./banner_day9.svg)

# 🏆 Day 9 — Mini Project

*The Grand Finale — Everything Combined*

![Matplotlib](https://img.shields.io/badge/-MATPLOTLIB-1a1a1a?style=for-the-badge)
![Data Visualization](https://img.shields.io/badge/DATA%20VISUALIZATION-1a5fb4?style=for-the-badge)
![Python](https://img.shields.io/badge/PYTHON-374151?style=for-the-badge)
![3.x](https://img.shields.io/badge/3.X-0969da?style=for-the-badge)
![Status](https://img.shields.io/badge/STATUS-1a1a1a?style=for-the-badge)
![In Progress](https://img.shields.io/badge/IN%20PROGRESS-d97706?style=for-the-badge)
![Challenge](https://img.shields.io/badge/CHALLENGE-1a1a1a?style=for-the-badge)
![Day 9/9](https://img.shields.io/badge/DAY%209%2F9-ea580c?style=for-the-badge)

*The final project of this 9-day Matplotlib journey — applying every technique learned so far to build one complete, real-world dashboard.*

</div>

---

## 🔷 Overview

Day 9 brings together everything learned across the previous 8 days into a single real-world mini project:

- Loading and preparing a real dataset
- Visualizing a trend over time with a **line plot**
- Comparing categories with a **bar chart**
- Analyzing distribution with a **histogram**
- Revealing relationships or proportions with a **scatter plot / pie chart**
- Combining all of the above into one organized **subplot dashboard**

This README currently covers **Steps 1-6** of the project (data loading through the combined dashboard). Steps 7-10 (styling & annotation, the full OO rebuild, high-resolution export, and the written insights) will be added once solved.

Every chart is saved as an image inside the `Output/` folder so the results are visible directly from this README.

---

## Step 1 — Choose & Load Data

**Theory:**
- The first step of any real visualization project is selecting a meaningful dataset and loading it into a usable format — typically a pandas DataFrame (from CSV) or NumPy arrays/Python lists for smaller, manually curated data.
- Choosing a dataset that's genuinely interesting (real sales figures, personal tracked data, etc.) makes the rest of the project far more engaging and easier to interpret.

**Points to note:**
- `pandas.read_csv()` is the standard way to load real-world tabular data; for smaller or self-collected data, plain lists/NumPy arrays work just as well.
- Taking a moment to inspect the data (`.head()`, `.describe()`, or simply printing the arrays) before plotting avoids visualizing mistakes later.

**Output:**

![Step 1 Output](./Output/Day9_q1.png)

---

## Step 2 — Line Plot: Trend Over Time

**Theory:**
- A line plot is the natural choice for showing how a key numeric variable changes over a continuous axis like time (months, days, quarters).
- This is usually the first chart built in a dashboard project, since it immediately answers "what's the overall trend?"

**Points to note:**
- Adding markers at each data point (as practiced back on Day 2) helps when the number of time periods is small enough that individual values matter.
- This chart forms the foundation that later steps (styling, OO rebuild) will build directly on top of.

**Output:**

![Step 2 Output](./Output/Day9_q2.png)

---

## Step 3 — Bar Chart: Category Comparison

**Theory:**
- A bar chart answers a different question than the line plot: not "how does it change over time?" but "how do the categories compare to each other?"
- Placing this alongside the line plot in the final dashboard gives two complementary views of the same underlying dataset.

**Points to note:**
- Sorting categories by value (as practiced on Day 3) often makes the comparison easier to read at a glance.
- Using a consistent color palette with the line plot from Step 2 keeps the eventual dashboard feeling cohesive rather than like four unrelated charts.

**Output:**

![Step 3 Output](./Output/Day9_q3.png)

---

## Step 4 — Histogram: Distribution Analysis

**Theory:**
- A histogram adds a third perspective: not trend, not category comparison, but the **spread/distribution** of a key numeric variable across all records in the dataset.
- This is especially valuable for spotting whether data is normally distributed, skewed, or has unusual clusters/outliers.

**Points to note:**
- Bin count (from Day 3) should be chosen based on how much detail is useful for this specific variable — too few bins hides structure, too many introduces noise.
- This chart is typically the one that reveals insights not visible in the line or bar charts alone.

**Output:**

![Step 4 Output](./Output/Day9_q4.png)

---

## Step 5 — Scatter or Pie: Relationship or Proportion

**Theory:**
- The final individual chart adds either a **scatter plot** (if the goal is to reveal a relationship between two numeric variables) or a **pie chart** (if the goal is to show a proportional breakdown of a whole) — whichever fits the dataset's story better.
- This step draws directly on Day 4's techniques and completes the "four different chart types" foundation the dashboard is built on.

**Points to note:**
- The choice between scatter and pie should be driven by the data and the question being asked, not just variety for its own sake.
- This is the last standalone chart before everything is combined into a single dashboard in Step 6.

**Output:**

![Step 5 Output](./Output/Day9_q5.png)

---

## Step 6 — Combine into Subplots Dashboard

**Theory:**
- Using `plt.subplots()` (from Day 5), all four charts built in Steps 2-5 are arranged together into a single 2x2 figure — turning four separate plots into one unified dashboard.
- This is the step where the project stops being "four charts" and becomes one coherent visual report.

**Points to note:**
- `plt.tight_layout()` and a shared `fig.suptitle()` (as practiced on Day 5) help the combined dashboard feel intentional rather than like four charts placed side by side by accident.
- Keeping consistent colors, fonts, and styling across all four subplots (built up from Steps 2-5) is what makes the final dashboard look genuinely professional.

**Output:**

![Step 6 Output](./Output/Day9_q6.png)


---

<div align="center">

## 🖋️ Matplotlib Interface

### *Crafted & Coded by*

# **Sudhanshu Dhande**

*B.Tech(AI & ML) | Dr. Babasaheb Ambedkar Technological University, Lonere*

</div>