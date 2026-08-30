<div align="center">

# 📊 Day 3 — Bar Charts & Histograms

*Categories • Distributions • Comparisons • Real-World Data*

![Matplotlib](https://img.shields.io/badge/-MATPLOTLIB-1a1a1a?style=for-the-badge)
![Data Visualization](https://img.shields.io/badge/DATA%20VISUALIZATION-1a5fb4?style=for-the-badge)
![Python](https://img.shields.io/badge/PYTHON-374151?style=for-the-badge)
![3.x](https://img.shields.io/badge/3.X-0969da?style=for-the-badge)
![Status](https://img.shields.io/badge/STATUS-1a1a1a?style=for-the-badge)
![In Progress](https://img.shields.io/badge/IN%20PROGRESS-d97706?style=for-the-badge)
![Challenge](https://img.shields.io/badge/CHALLENGE-1a1a1a?style=for-the-badge)
![Day 3/8](https://img.shields.io/badge/DAY%203%2F8-ea580c?style=for-the-badge)

*A hands-on practice log exploring how to compare categorical data with bar charts and visualize the distribution of numerical data with histograms — moving from single-category comparisons to full real-world datasets.*

</div>

---

## 🔷 Overview

On Day 3 of this Matplotlib learning journey, the focus shifted from lines to **comparing quantities and understanding distributions**. This day covers two of the most widely used chart types in real-world data analysis:

- Drawing **vertical bar charts** (`plt.bar()`) to compare categorical values
- Drawing **horizontal bar charts** (`plt.barh()`) for long category labels
- Building **grouped** and **stacked** bar charts for multi-series comparisons
- Adding **custom colors** and **data labels** to bars
- Applying bar charts to **real-world data** (sales, sports, weather, personal study hours)
- Creating **histograms** to show the distribution of continuous numeric data
- Understanding the effect of **bin count** on histogram shape
- Comparing **overlapping histograms**, **cumulative histograms**, and **horizontal histograms**
- Applying histograms to **real-world personal data** (screen time, ages, bills)

Each question below is solved in its own script, and every plot is saved as an image inside the `Output/` folder so the results are visible directly from this README.

---

# 🟩 Part 1 — Bar Chart Questions (10/10 Solved)

## Q1 — Vertical Bar Chart of Subject Marks

**Theory:**
- `plt.bar(categories, values)` is the core function for a vertical bar chart.
- The x-axis holds categorical labels (subject names), and the y-axis holds their corresponding numeric values (marks).
- Vertical bars are the most intuitive way to compare a small number of categories at a glance.

**Points to note:**
- Bar height is directly proportional to the value — no scaling distortion should be introduced.
- Works best when there are 3–8 categories; beyond that, labels can get cramped.

**Output:**

![Q1 Output](./Output/Day3_q1.png)

---

## Q2 — Horizontal Bar Chart of Country Population

**Theory:**
- `plt.barh(categories, values)` flips the orientation — categories go on the y-axis, values extend horizontally.
- Horizontal bars are preferred when category names are **long** (like full country names), since horizontal space allows more room for text without rotation or truncation.

**Points to note:**
- Reading order is typically top-to-bottom, so sorting data (largest to smallest) improves readability.
- `barh()` uses the same customization parameters (`color`, `edgecolor`, etc.) as `bar()`.

**Output:**

![Q2 Output](./Output/Day3_q2.png)

---

## Q3 — Product Sales Comparison (Retail Data)

**Theory:**
- A classic real-world use case: comparing sales figures across multiple products in a store.
- This is the kind of chart used in actual business dashboards and quarterly sales reports.

**Points to note:**
- Sorting products by sales value (descending) often communicates the story faster than alphabetical order.
- Adding a title that states the time period (e.g., "Monthly Sales — June") adds important context.

**Output:**

![Q3 Output](./Output/Day3_q3.png)

---

## Q4 — Bar Chart with Custom Colors per Bar

**Theory:**
- The `color` parameter in `plt.bar()` can accept a **list of colors**, one for each bar, instead of a single color for all bars.
- This is useful for visually separating categories or highlighting one specific bar (e.g., the highest value).

**Points to note:**
- Example: `plt.bar(categories, values, color=['#2ea44f', '#38bdf8', '#facc15', '#a78bfa', '#f87171'])`.
- Overusing too many bright colors can reduce readability — a consistent, limited palette works best.

**Output:**

![Q4 Output](./Output/Day3_q4.png)

---

## Q5 — Grouped Bar Chart (2 Students Comparison)

**Theory:**
- A grouped bar chart places multiple bars **side by side** within each category group — useful for comparing two or more series across the same categories.
- Achieved by manually offsetting the x-positions of each group using NumPy (`np.arange()` + a small width offset).

**Points to note:**
- Bar width must be chosen carefully so bars don't overlap or leave awkward gaps.
- A legend is essential here since each color represents a different student/series.

**Output:**

![Q5 Output](./Output/Day3_q5.png)

---

## Q6 — Stacked Bar Chart (Monthly Expenses)

**Theory:**
- A stacked bar chart shows multiple values **stacked on top of each other** within a single bar per category — useful for showing both individual components and their total.
- Achieved using the `bottom` parameter in `plt.bar()`, which offsets each new stack from the top of the previous one.

**Points to note:**
- Best used when the **total** (sum of all components) is just as meaningful as the individual parts.
- Too many stacked segments (more than 3-4) can make individual values hard to compare.

**Output:**

![Q6 Output](./Output/Day3_q6.png)

---

## Q7 — Real-World: Cricket Batsman's Runs (Last 5 Matches)

**Theory:**
- A simple, relatable real-world application — tracking performance trends over recent events (matches, games, sessions).
- Highlights how bar charts are used outside of business/academic contexts too — in sports analytics.

**Points to note:**
- Match numbers or dates typically go on the x-axis, runs scored on the y-axis.
- A horizontal reference line (average runs) can be added for extra context.

**Output:**

![Q7 Output](./Output/Day3_q7.png)

---

## Q8 — Bar Chart with Data Labels

**Theory:**
- Adding **data labels** (the exact numeric value) directly above each bar removes the need for the viewer to estimate values from the y-axis.
- Two common approaches: manually using `plt.text()` in a loop, or the built-in `ax.bar_label()` (available in newer Matplotlib versions).

**Points to note:**
- Data labels are especially valuable in reports/presentations where precision matters more than just visual comparison.
- Label position should be slightly above the bar top to avoid overlapping with the bar itself.

**Output:**

![Q8 Output](./Output/Day3_q8.png)

---

## Q9 — Real-World: Monthly Average Temperature

**Theory:**
- A classic real-world dataset — average temperature per month across a year — often used to teach seasonal/cyclical trends.
- Demonstrates how a bar chart can reveal patterns over time, even though bar charts are typically for categorical (not time-series) data.

**Points to note:**
- Months act as categories (Jan–Dec) rather than a continuous timeline.
- Color gradients (cool to warm colors) can be used to visually reinforce temperature values.

**Output:**

![Q9 Output](./Output/Day3_q9.png)

---

## Q10 — Real-World: Weekly Study Hours

**Theory:**
- A personal, self-tracked dataset — daily study hours across a week (Mon–Sun) — demonstrates how bar charts apply to everyday self-analysis, not just business data.
- Encourages the habit of visualizing one's own real data, reinforcing all concepts learned in this section.

**Points to note:**
- Weekends vs weekdays often show a visually distinct pattern — a good opportunity to add annotations or color-coding.
- This kind of self-tracked bar chart is a common addition to personal portfolio/GitHub projects.

**Output:**

![Q10 Output](./Output/Day3_q10.png)

---

# 🟦 Part 2 — Histogram Questions

## Q11 — Histogram of 100 Random Exam Scores

**Theory:**
- `plt.hist()` groups continuous numeric data into "bins" (ranges) and shows how many values fall into each range.
- Randomly generated data using `numpy.random.normal()` produces a bell-curve-like (normal) distribution — a common baseline for understanding histogram shape.

**Points to note:**
- The height of each bar represents the **frequency** (count) of values in that bin range, not a single data point.
- A normal distribution typically produces a symmetric, bell-shaped histogram.

**Output:**

![Q11 Output](./Output/Day3_q11.png)

---

## Q12 — Effect of Bin Count (`bins=10` vs `bins=30`)

**Theory:**
- The `bins` parameter controls how many intervals the data range is divided into.
- **Fewer bins** (e.g., 10) create a smoother, more generalized shape — good for spotting the overall trend but hides finer detail.
- **More bins** (e.g., 30) reveal finer detail and small fluctuations, but can also introduce noise, making the pattern harder to read.
- Choosing the right bin count is a balance between oversimplification and overcomplication.

**Points to note:**
- There's no single "correct" bin count — it depends on the dataset size and what level of detail is useful.
- Comparing both side by side is the best way to understand this trade-off visually.

**Outputs:**

![Q12 Output 1 — bins=10](./Output/Day3_q12_1.png)

![Q12 Output 2 — bins=30](./Output/Day3_q12_2.png)

---

## Q13 — Histogram of Heights (200 People)

**Theory:**
- A real-world biometric-style dataset — human heights typically follow a roughly normal distribution across a large population.
- Demonstrates how histograms are used in fields like healthcare, anthropometry, and demographic research.

**Points to note:**
- Larger sample sizes (200 vs 30) tend to produce smoother, more reliable-looking distributions.
- Bin width should be chosen relative to the natural spread of the data (e.g., height in cm might use bins of width 2-5).

**Output:**

![Q13 Output](./Output/Day3_q13.png)

---

## Q14 — Histogram of Customer Ages (Business Data)

**Theory:**
- A practical business analytics use case — understanding the age distribution of customers helps with marketing and product decisions.
- This kind of histogram is common in customer segmentation and demographic analysis.

**Points to note:**
- Age data is often skewed rather than perfectly normal (e.g., more young adults than seniors) — histograms reveal this skew clearly.
- Business insights (e.g., "most customers are aged 25-35") can be read directly off the tallest bins.

**Output:**

![Q14 Output](./Output/Day3_q14.png)

---

## Q15 — Histogram with Custom Color & Edge Color

**Theory:**
- The `edgecolor` parameter draws a border around each bin, visually separating adjacent bars that might otherwise blend together (especially when bins are narrow).
- Combined with a custom `color`, this improves both aesthetics and readability.

**Points to note:**
- `edgecolor='black'` (or a dark theme-matching color) is a simple change with a noticeable visual improvement.
- This is a good habit to apply to all histograms by default for cleaner presentation.

**Output:**

![Q15 Output](./Output/Day3_q15.png)

---

## Q16 — Two Overlapping Histograms (Class A vs Class B)

**Theory:**
- Plotting two histograms on the same axes allows direct visual comparison of two distributions (e.g., marks of two different classes).
- The `alpha` parameter (transparency, 0 to 1) allows both histograms to be seen even where they overlap.

**Points to note:**
- A lower `alpha` (like 0.5-0.6) for both histograms ensures neither one fully hides the other.
- Different colors for each group plus a legend are essential for this comparison to make sense.

**Output:**

![Q16 Output](./Output/Day3_q16.png)

---

## Q17 — Horizontal Histogram

**Theory:**
- Setting `orientation='horizontal'` in `plt.hist()` flips the histogram so bins are stacked vertically and frequency extends horizontally.
- Useful in dashboards where vertical space is limited, or when paired with other horizontal charts for visual consistency.

**Points to note:**
- Axis labels must be swapped accordingly (frequency becomes the x-axis, value range becomes the y-axis).
- Less commonly used than vertical histograms, but valuable for specific layout needs.

**Output:**

![Q17 Output](./Output/Day3_q17.png)

---

## Q18 — Cumulative Histogram

**Theory:**
- Setting `cumulative=True` changes each bin to show the **running total** of all values up to and including that bin, rather than just its own count.
- This produces an S-shaped (or straight, depending on distribution) curve showing how data accumulates as values increase.

**Points to note:**
- Useful for answering questions like "what percentage of values fall below X?" directly from the chart.
- The final bar always reaches the total dataset size (100% of all values).

**Output:**

![Q18 Output](./Output/Day3_q18.png)

---

## Q19 — Real-World: Daily Screen Time Over a Month

**Theory:**
- A personal, self-tracked dataset — daily screen time (in hours) recorded over 30 days — is a great real-life application of histograms for self-awareness and habit tracking.
- Demonstrates how the same technique used for exam scores or business data applies equally well to everyday personal data.

**Points to note:**
- Adding a vertical reference line for the **average** screen time gives immediate context to where most days fall relative to the mean.
- This kind of self-tracked visualization is a strong addition to a personal data-science portfolio.

**Output:**

![Q19 Output](./Output/Day3_q19.png)

---

<div align="center">

## 🖋️ Matplotlib Interface

### *Crafted & Coded by*

# **Sudhanshu Dhande**

*B.Tech(AI & ML) | Dr. Babasaheb Ambedkar Technological University, Lonere*

</div>