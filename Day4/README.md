<div align="center">

![Day 4 Banner](./banner_day4.svg)

# 🔵🟡 Day 4 — Scatter Plots & Pie Charts

*Relationships • Correlations • Proportions • Real-World Data*

![Matplotlib](https://img.shields.io/badge/-MATPLOTLIB-1a1a1a?style=for-the-badge)
![Data Visualization](https://img.shields.io/badge/DATA%20VISUALIZATION-1a5fb4?style=for-the-badge)
![Python](https://img.shields.io/badge/PYTHON-374151?style=for-the-badge)
![3.x](https://img.shields.io/badge/3.X-0969da?style=for-the-badge)
![Status](https://img.shields.io/badge/STATUS-1a1a1a?style=for-the-badge)
![In Progress](https://img.shields.io/badge/IN%20PROGRESS-d97706?style=for-the-badge)
![Challenge](https://img.shields.io/badge/CHALLENGE-1a1a1a?style=for-the-badge)
![Day 4/8](https://img.shields.io/badge/DAY%204%2F8-ea580c?style=for-the-badge)
![Bonus](https://img.shields.io/badge/BONUS-3D%20VISUAL-7c3aed?style=for-the-badge)

*A hands-on practice log exploring how to reveal relationships between two variables using scatter plots, and how to represent proportions of a whole using pie charts — including a bonus 3D visualization.*

</div>

---

## 🔷 Overview

On Day 4 of this Matplotlib learning journey, the focus shifted to **relationships and proportions** — two very different but equally important visual stories:

- Plotting **scatter charts** to reveal correlation between two continuous variables
- Encoding a **third dimension** into a 2D scatter plot using marker size and color
- Applying **colormaps (`cmap`)** and **colorbars** to add meaning to color-coded data
- Comparing **multiple groups** on the same scatter chart
- Applying scatter plots to **real-world data** (health, business, automobiles, self-tracking)
- Building **pie charts** to show proportions of a whole
- Using **percentage labels**, **exploded slices**, and **donut-style** pie charts
- Placing **legends** outside a pie chart for cleaner slice-only visuals
- Applying pie charts to **real-world personal and business data**
- **Bonus:** stepping into the third dimension with a 3D scatter plot using `mplot3d`

Each question below is solved in its own script, and every plot is saved as an image inside the `Output/` folder so the results are visible directly from this README.

---

# 🔵 Part 1 — Scatter Plot Questions (10/10)

## Q1 — Study Hours vs Exam Marks (30 Students)

**Theory:**
- `plt.scatter(x, y)` plots individual data points rather than connecting them with a line — each point represents one observation (one student).
- This is the go-to chart for checking whether two continuous variables move together.

**Points to note:**
- A clear upward-sloping cluster of points suggests a positive correlation (more study hours → higher marks).
- Outliers (points far from the general trend) are immediately visible in a scatter plot, unlike in a bar or line chart.

**Output:**

![Q1 Output](./Output/Day4_q1.png)

---

## Q2 — Height vs Weight (50 People, Health Data)

**Theory:**
- A classic real-world biometric relationship — height and weight are generally positively correlated across a population.
- Health and fitness datasets commonly use scatter plots to visualize such correlations before applying statistical models.

**Points to note:**
- The spread (scatter) around the general trend line shows natural human variation.
- This kind of plot is often a precursor to fitting a regression line (a further, more advanced step).

**Output:**

![Q2 Output](./Output/Day4_q2.png)

---

## Q3 — Custom Marker Color and Size

**Theory:**
- The `c` parameter controls marker color, and `s` controls marker size — both can be a single fixed value or a list/array of values (one per point).
- Adjusting these purely for aesthetics (not encoding extra data yet) helps make a scatter plot visually distinct and readable.

**Points to note:**
- Larger markers (`s=100+`) work well for a small number of points; smaller markers (`s=10-20`) suit dense datasets.
- A single custom color (instead of default blue) helps match a plot to a broader theme or report style.

**Output:**

![Q3 Output](./Output/Day4_q3.png)

---

## Q4 — Marker Size Encoding a Third Variable (Population)

**Theory:**
- Scatter plots can encode more than two dimensions of data — here, `s` (marker size) represents a third variable (e.g., city population), turning a simple 2D plot into a mini "bubble chart."
- This technique is widely used in data journalism (e.g., the classic Gapminder-style bubble charts).

**Points to note:**
- Marker sizes should usually be scaled (e.g., `s = population / 10000`) so they remain visually reasonable, not overwhelming or invisible.
- A legend or reference scale helps viewers interpret what the bubble size actually means.

**Output:**

![Q4 Output](./Output/Day4_q4.png)

---

## Q5 — Color Gradient with `cmap`

**Theory:**
- The `cmap` (colormap) parameter maps a numeric value (passed via `c`) to a range of colors, such as `'viridis'`, `'plasma'`, or `'coolwarm'`.
- This effectively encodes a **fourth dimension** of information (beyond x, y, and size) directly into color.

**Points to note:**
- `'viridis'` is a popular perceptually-uniform colormap — it looks consistent even in grayscale/print.
- Color gradients are most useful when the numeric value has a meaningful range (e.g., temperature, score, elevation).

**Output:**

![Q5 Output](./Output/Day4_q5.png)

---

## Q6 — Two Groups on the Same Scatter Chart (Class A vs Class B)

**Theory:**
- Plotting two separate `plt.scatter()` calls on the same axes — each with a distinct color and label — allows direct visual comparison between two categorical groups.
- This is essentially the scatter-plot equivalent of a grouped bar chart.

**Points to note:**
- A legend is essential here to identify which color belongs to which group.
- Overlapping clusters (or clearly separated clusters) immediately reveal whether the two groups behave differently.

**Output:**

![Q6 Output](./Output/Day4_q6.png)

---

## Q7 — Real-World: Advertising Spend vs Sales Revenue

**Theory:**
- A common business analytics use case — checking whether increased advertising spend correlates with higher sales revenue.
- This kind of scatter plot often precedes deeper analysis like regression modeling or ROI calculations.

**Points to note:**
- A positive trend supports continued ad investment; a flat or negative trend would prompt reconsideration of marketing strategy.
- Real business datasets often have more noise/scatter than textbook examples — this is expected and worth discussing.

**Output:**

![Q7 Output](./Output/Day4_q7.png)

---

## Q8 — Adding a Colorbar

**Theory:**
- When a scatter plot uses `c` and `cmap` to encode a numeric value in color, a **colorbar** (`plt.colorbar()`) is essential — it acts as the "legend" for that color gradient, showing what each shade represents.
- Without a colorbar, colored scatter points are visually interesting but not actually interpretable.

**Points to note:**
- `plt.colorbar()` is typically called right after `plt.scatter()`, and can be labeled with `.set_label("Variable Name")`.
- Always double-check that the colorbar's scale makes sense relative to the actual data range.

**Output:**

![Q8 Output](./Output/Day4_q8.png)

---

## Q9 — Real-World: Car Speed vs Fuel Efficiency

**Theory:**
- A classic automobile dataset relationship — fuel efficiency (mileage) often decreases as speed increases beyond a certain point, due to aerodynamic drag and engine load.
- This is a good example of a **negative or non-linear correlation**, unlike the mostly-positive examples earlier.

**Points to note:**
- Non-linear patterns (like a curve rather than a straight trend) are easy to spot in scatter plots but would be missed in a simple bar chart.
- This kind of chart is used in real automotive engineering and fuel-economy studies.

**Output:**

![Q9 Output](./Output/Day4_q9.png)

---

## Q10 — Real-World: Sleep Hours vs Next-Day Productivity

**Theory:**
- A personal, self-tracked dataset — logging sleep hours and rating the next day's focus/productivity reveals a very relatable real-life correlation.
- This mirrors how scatter plots are used in personal analytics and quantified-self tracking.

**Points to note:**
- Even a small, self-collected dataset (e.g., 20-30 days) can reveal a meaningful visual pattern.
- This kind of personal scatter plot is a great, relatable addition to a portfolio project.

**Output:**

![Q10 Output](./Output/Day4_q10.png)

---

# 🟡 Part 2 — Pie Chart Questions (11/20)

## Q11 — Basic Pie Chart of Mobile Brand Market Share

**Theory:**
- `plt.pie(sizes, labels=labels)` is the core function for a pie chart — it automatically converts raw values into proportional slice angles.
- Pie charts are best suited for showing **parts of a whole**, not for precise value comparison.

**Points to note:**
- Matplotlib automatically calculates each slice's angle based on its proportion of the total sum.
- Works best with a small number of categories (ideally under 6-7) to remain readable.

**Output:**

![Q11 Output](.//Output/Day4_q11.png)

---

## Q12 — Percentage Labels with `autopct`

**Theory:**
- The `autopct` parameter automatically calculates and displays the percentage each slice represents, formatted using a string like `'%1.1f%%'` (one decimal place).
- This removes the need for the viewer to mentally estimate proportions.

**Points to note:**
- `'%1.1f%%'` shows one decimal (e.g., "23.5%"); `'%1.0f%%'` would round to a whole number.
- Percentage labels are almost always a good default addition to any pie chart.

**Output:**

![Q12 Output](./Output/Day4_q12.png)

---

## Q13 — Exploded Slice Highlighting the Largest Category

**Theory:**
- The `explode` parameter accepts a list of offsets (one per slice) — a non-zero value visually "pulls" that slice slightly away from the center, drawing attention to it.
- Commonly used to highlight the largest, most important, or most surprising category.

**Points to note:**
- A small explode value (like 0.1) is usually enough — too much separation can make the chart look broken apart.
- Only one slice is typically exploded at a time to preserve the visual hierarchy.

**Output:**

![Q13 Output](./Output/Day4_q13.png)

---

## Q14 — Real-World: Monthly Budget Breakdown

**Theory:**
- A highly practical, real-world use case — visualizing how monthly income is distributed across rent, food, savings, and entertainment.
- Personal finance is one of the most common real-life applications of pie charts.

**Points to note:**
- Categories should ideally sum to 100% of the budget for the chart to be meaningful.
- This kind of chart is frequently used in personal finance apps and budgeting dashboards.

**Output:**

![Q14 Output](./Output/Day4_q14.png)

---

## Q15 — Custom Colors for Each Slice

**Theory:**
- The `colors` parameter accepts a list of colors (one per slice), overriding Matplotlib's default color cycle.
- Custom colors help match a pie chart to a brand, theme, or the rest of a report/dashboard.

**Points to note:**
- Consistent color choices across multiple charts in the same report improve visual coherence.
- Avoid very similar shades for adjacent slices — it can make them hard to tell apart.

**Output:**

![Q15 Output](./Output/Day4_q15.png)

---

## Q16 — Donut Chart Using `wedgeprops`

**Theory:**
- A donut chart is a pie chart with a hole in the center, created by passing `wedgeprops=dict(width=0.4)` (or similar) to `plt.pie()`.
- The hollow center is often used to display a summary number or label (like a KPI dashboard).

**Points to note:**
- Donut charts are visually modern and widely used in dashboards and infographics.
- The `width` value controls how thick the ring is — smaller values create a thinner ring.

**Output:**

![Q16 Output](./Output/Day4_q16.png)

---

## Q17 — Real-World: Daily Activity Time Breakdown

**Theory:**
- A personal time-tracking dataset — visualizing how a full day is split between sleep, work, study, and leisure.
- This is a very common self-awareness/productivity visualization used in quantified-self tracking.

**Points to note:**
- All categories should add up to 24 hours (or 100% of the day) for the chart to be accurate.
- This kind of chart often reveals surprising insights about where time actually goes versus where one assumes it goes.

**Output:**

![Q17 Output](./Output/Day4_q17.png)

---

## Q18 — Legend Outside the Chart (Instead of Slice Labels)

**Theory:**
- Instead of placing labels directly on/next to each slice, `plt.legend()` can be used to place a labeled key **outside** the pie chart entirely.
- This is especially useful when category names are long or when there are many slices, since it avoids cluttering the chart itself.

**Points to note:**
- Achieved by calling `plt.pie()` without the `labels` parameter, then adding `plt.legend(labels, loc='center left', bbox_to_anchor=(1, 0.5))`.
- This keeps the pie chart visually clean while still providing full category information.

**Output:**

![Q18 Output](./Output/Day4_q18.png)

---

## Q19 — Real-World: Mock Election Vote Share

**Theory:**
- A relatable real-world-style dataset — visualizing the vote share of 5 political parties in a mock election.
- Pie charts are one of the most common chart types used in real election result reporting.

**Points to note:**
- With 5 categories, careful color choice becomes important to keep all slices visually distinct.
- Percentage labels are almost mandatory here, since exact vote share is usually the key information being communicated.

**Output:**

![Q19 Output](./Output/Day4_q19.png)

---

## Q20 — Real-World: How You Spent Your Last 24 Hours

**Theory:**
- A personal, self-tracked pie chart — breaking down the last 24 hours into sleep, screen time, study, and other activities.
- Ties together everything learned in this section into one final, relatable, self-reflective visualization.

**Points to note:**
- This kind of chart works well as a recurring personal-tracking exercise (e.g., comparing weekday vs weekend breakdowns).
- A well-labeled, well-colored 24-hour pie chart is a simple but effective portfolio piece.

**Output:**

![Q20 Output](./Output/Day4_q20.png)

---

# 🟣 Bonus — Stepping Into 3D

## Bonus Q — 3D Scatter Visualization

**Theory:**
- Matplotlib's `mplot3d` toolkit extends the standard 2D scatter plot into three dimensions, using `ax = fig.add_subplot(111, projection='3d')`.
- A 3D scatter plot (`ax.scatter(x, y, z, c=z, cmap=...)`) adds a genuine third numeric axis, rather than simulating depth through size or color alone.
- This is commonly used in scientific data analysis, machine learning (visualizing clusters in 3 feature dimensions), and spatial data exploration.

**Points to note:**
- The `view_init(elev, azim)` function controls the viewing angle — adjusting elevation and azimuth changes how the 3D structure is perceived.
- Combining a `cmap` color gradient with true 3D positioning (as done here) gives four dimensions of information in a single chart: X, Y, Z, and color.
- 3D plots are visually striking but should be used carefully — they can be harder to read precisely than 2D charts, so they work best for exploration and presentation rather than precise value lookup.

**Output:**

![Bonus 3D Output](./Output/Day4_bonus_3d_scatter.png)

---

<div align="center">

## 🖋️ Matplotlib Interface

### *Crafted & Coded by*

# **Sudhanshu Dhande**

*B.Tech(AI & ML) | Dr. Babasaheb Ambedkar Technological University, Lonere*

</div>
