<div align="center">

![Day 8 Banner](./banner_day8.svg)

# 🟩 Day 8 — Stack Plot

*Layered Area Charts • Cumulative Trends • Real-World Data*

![Matplotlib](https://img.shields.io/badge/-MATPLOTLIB-1a1a1a?style=for-the-badge)
![Data Visualization](https://img.shields.io/badge/DATA%20VISUALIZATION-1a5fb4?style=for-the-badge)
![Python](https://img.shields.io/badge/PYTHON-374151?style=for-the-badge)
![3.x](https://img.shields.io/badge/3.X-0969da?style=for-the-badge)
![Status](https://img.shields.io/badge/STATUS-1a1a1a?style=for-the-badge)
![Completed](https://img.shields.io/badge/COMPLETED-16a34a?style=for-the-badge)
![Challenge](https://img.shields.io/badge/CHALLENGE-1a1a1a?style=for-the-badge)
![Day 8/9](https://img.shields.io/badge/DAY%208%2F9-ea580c?style=for-the-badge)

*A hands-on practice log exploring how to visualize how multiple categories combine and evolve together over time, using Matplotlib's stack plot — layering data series into one cumulative, continuous area chart.*

</div>

---

## 🔷 Overview

On Day 8 of this Matplotlib learning journey, the focus shifted to **layered, cumulative data over time** using `plt.stackplot()`:

- Building a basic stack plot with multiple stacked data series
- Applying custom colors to each layer
- Adding a legend for a multi-layer stack plot
- Applying stack plots to **real-world data** (business revenue, personal time-tracking, energy consumption)
- Comparing a stack plot against a regular multi-line plot — understanding when each is the better choice
- Exploring the `baseline` parameter (`'wiggle'`, `'sym'`) and how it changes the stack's shape
- Polishing stack plots with transparency (`alpha`) and gridlines

Each question below is solved in its own script, and every plot is saved as an image inside the `Output/` folder so the results are visible directly from this README.

---

## Q1 — Basic Stack Plot (3 Categories, 5 Time Periods)

**Theory:**
- `plt.stackplot()` takes an x-axis series plus two or more y-axis series, and draws each y-series as a filled band stacked on top of the previous one.
- By default the first category sits directly on the x-axis (baseline = 0), the second category is stacked on top of the first, and so on — so the top edge of the stack always represents the running total of every category combined.
- This makes it a natural fit whenever the "whole" is made up of parts that add up to something meaningful, like a total across a handful of time periods.

**Points to note:**
- All category arrays must be the same length as the x-axis array, since each value lines up with a specific time period.
- Even with no colors or legend specified, Matplotlib automatically assigns a distinct default color to each layer.

**Output:**

![Q1 Output](./Output/Day8_q1.png)

---

## Q2 — Custom Colors for Each Layer

**Theory:**
- `plt.stackplot()` accepts a `colors` parameter — a list of color values passed in the same order as the data series — to override Matplotlib's default color cycle.
- Colors can be given as hex codes, named colors, or RGB(A) tuples, exactly like in any other Matplotlib plot type.
- Choosing colors deliberately (rather than relying on defaults) makes a stack plot easier to read at a glance, especially once real, meaningful category names are involved.

**Points to note:**
- The length of the `colors` list should match the number of data series passed to `stackplot()`, otherwise Matplotlib will cycle through or reuse colors unexpectedly.
- Custom colors are purely visual — they don't affect how the layers are calculated or stacked.

**Output:**

![Q2 Output](./Output/Day8_q2.png)

---

## Q3 — Adding a Legend to a Stack Plot

**Theory:**
- Unlike `plt.plot()`, `plt.stackplot()` doesn't add a legend entry automatically for each series just by calling `plt.legend()` — since each stacked layer is a filled polygon (`PolyCollection`), not a labeled line object.
- Passing a `labels=[...]` list to `stackplot()` (in the same order as the data series) tells Matplotlib what name to associate with each layer.
- Once labels are set, a normal `plt.legend()` call will correctly display and order the legend entries.

**Points to note:**
- Without the `labels` argument, calling `plt.legend()` on a stack plot either shows nothing useful or throws unlabeled entries — labels must be explicitly provided.
- Legend placement (`loc="upper left"`, etc.) matters more here than in a line plot, since stacked layers already occupy a large portion of the chart area.

**Output:**

![Q3 Output](./Output/Day8_q3.png)

---

## Q4 — Real-World: Revenue Breakdown by Product Line

**Theory:**
- A common real-world use case: showing how a company's total revenue is composed of several product lines, and how that composition shifts over time.
- The top edge of the stack shows total revenue trend at a glance, while the thickness of each band shows how much each product line is contributing at any given month.

**Points to note:**
- This is a good example of where a stack plot is *more* useful than a multi-line plot — the total revenue trend is often just as important as each product line's individual trend.
- Using `alpha` and `grid()` here (styling learned earlier) makes even a "business" chart like this presentation-ready.

**Output:**

![Q4 Output](./Output/Day8_q4.png)

---

## Q5 — Real-World: Daily Time Spent on 4 Activities

**Theory:**
- A relatable personal-tracking example: visualizing how a day's 24 hours are split across 4 activities (Work, Sleep, Leisure, Chores) across a full week.
- Since the categories are parts of a whole (a day), the stack plot's cumulative top edge is naturally meaningful here — it shows the total tracked hours per day at a glance.

**Points to note:**
- This example also highlights a weekday-vs-weekend pattern clearly (e.g., work hours dropping and leisure hours rising on Sat/Sun) — something that's much harder to spot from a table of raw numbers.
- `ncol` in `plt.legend()` is a handy way to keep a 4-category legend compact and readable instead of stretching down the side of the chart.

**Output:**

![Q5 Output](./Output/Day8_q5.png)

---

## Q6 — Stack Plot vs Regular Multi-Line Plot

**Theory:**
- A stack plot and a regular multi-line plot can show the exact same underlying data, but they answer different questions visually.
- A **multi-line plot** shows each series independently — ideal for comparing the *shape and trend* of each category on its own.
- A **stack plot** shows each series layered on top of the others — ideal for showing both individual contribution *and* the combined total at every point.

**Points to note:**
- If the total (sum of all series) is meaningful, a stack plot communicates that instantly; a multi-line plot does not show the total at all.
- If precise comparison between individual series values matters more than the total, a multi-line plot is easier to read, since overlapping stacked layers can be harder to judge by eye.

**Output:**

![Q6 Output](./Output/Day8_q6.png)

---

## Q7 — `baseline` Parameter: `'wiggle'` vs `'sym'`

**Theory:**
- The `baseline` parameter in `plt.stackplot()` controls how the stack is vertically anchored, changing its overall visual shape without changing the underlying data.
- `'zero'` (the default) anchors the bottom layer at y=0 — the standard, most common stack plot shape.
- `'sym'` centers the entire stack symmetrically around zero, producing a shape that expands both upward and downward from the middle.
- `'wiggle'` minimizes the weighted wiggle of the layers over time, producing a smoother, flowing "streamgraph" style shape often used in more artistic or exploratory data visualizations.

**Points to note:**
- `'wiggle'` and `'sym'` are primarily used for aesthetic, flowing visualizations (like streamgraphs) rather than for precise value reading.
- Switching `baseline` is a one-parameter change — a good way to explore alternative visual styles from the same dataset.

**Output:**

![Q7 Output](./Output/Day8_q7.png)

---

## Q8 — Real-World: Energy Consumption by Source (12 Months)

**Theory:**
- A practical, real-world use case — visualizing how a region's or company's energy consumption is split across sources (solar, wind, coal, gas) over a full year.
- This is exactly the kind of chart used in real energy-sector reports and sustainability dashboards to show both the total energy usage and the shifting mix of sources over time.

**Points to note:**
- A stack plot here makes it easy to see if the *proportion* of renewable sources (solar, wind) is growing relative to non-renewable ones (coal, gas), even while the total energy usage changes.
- Consistent, intuitive color choices (e.g., yellow for solar, blue for wind, dark tones for coal/gas) make this kind of chart far easier to interpret at a glance.

**Output:**

![Q8 Output](./Output/Day8_q8.png)

---

## Q9 — Polished Stack Plot with Transparency & Gridlines

**Theory:**
- Adding `alpha` (transparency) to a stack plot softens the layers visually and can help gridlines remain faintly visible even underneath the filled areas.
- Combined with `plt.grid()`, this turns a purely functional stack plot into a more presentation-ready, polished visual — consistent with the styling techniques covered on Day 6.

**Points to note:**
- A slightly reduced `alpha` (around 0.85-0.9) is usually enough to add polish without making the layers look washed out or hard to distinguish.
- This question ties together stack plots (Day 8) with the styling techniques (Day 6), reinforcing that customization applies across every chart type learned so far.

**Output:**

![Q9 Output](./Output/Day8_q9.png)

---

## Q10 — Real-World: Personal Weekly Expenses Breakdown

**Theory:**
- The final, most personal exercise of the day — visualizing one's own weekly expenses (rent, food, travel, savings) across a full month using a stack plot.
- This mirrors how personal finance apps and budgeting dashboards often show spending category breakdowns evolving week by week.

**Points to note:**
- Because rent is typically a large, constant layer, it's often useful to place it at the bottom of the stack so the more variable categories (food, travel) are easier to compare on top.
- This kind of self-tracked stack plot is a strong, relatable addition to a personal finance or data-visualization portfolio.

**Output:**

![Q10 Output](./Output/Day8_q10.png)

---

<div align="center">

## 🖋️ Matplotlib Interface

### *Crafted & Coded by*

# **Sudhanshu Dhande**

*B.Tech (AI & ML) | Dr. Babasaheb Ambedkar Technological University, Lonere*

</div>