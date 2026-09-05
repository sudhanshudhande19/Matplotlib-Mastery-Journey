<div align="center">

![Day 6 Banner](./banner_day6.svg)

# 🎨 Day 6 — Styling, Annotations & Ticks

*Annotations • Custom Ticks • Style Sheets • Gridlines*

![Matplotlib](https://img.shields.io/badge/-MATPLOTLIB-1a1a1a?style=for-the-badge)
![Data Visualization](https://img.shields.io/badge/DATA%20VISUALIZATION-1a5fb4?style=for-the-badge)
![Python](https://img.shields.io/badge/PYTHON-374151?style=for-the-badge)
![3.x](https://img.shields.io/badge/3.X-0969da?style=for-the-badge)
![Status](https://img.shields.io/badge/STATUS-1a1a1a?style=for-the-badge)
![In Progress](https://img.shields.io/badge/IN%20PROGRESS-d97706?style=for-the-badge)
![Challenge](https://img.shields.io/badge/CHALLENGE-1a1a1a?style=for-the-badge)
![Day 6/8](https://img.shields.io/badge/DAY%206%2F8-ea580c?style=for-the-badge)

*A hands-on practice log exploring how to turn a functional plot into a polished, presentation-ready visual — using annotations, custom tick labels, gridlines, and built-in style themes.*

</div>

---

## 🔷 Overview

On Day 6 of this Matplotlib learning journey, the focus shifted to **polish and presentation** — taking plots that already work and making them genuinely readable and professional:

- Highlighting key data points using `plt.annotate()` with arrows
- Placing free-floating text labels using `plt.text()`
- Adding and customizing **gridlines** for better readability
- Customizing **tick labels** on both axes (e.g., showing month names instead of numbers)
- Applying **built-in style sheets** (`'ggplot'`, `'dark_background'`, etc.) for instant visual themes
- Rotating tick labels to prevent overlap with long category names
- Applying everything to **real-world data** (stock prices, temperature, personal savings)

Each question below is solved in its own script, and every plot is saved as an image inside the `Output/` folder so the results are visible directly from this README.

---

## Q1 — Annotating the Highest Value with an Arrow

**Theory:**
- `plt.annotate()` draws both a text label and an arrow pointing to a specific data coordinate, making it the go-to tool for highlighting a single important point on a chart.
- The function takes two key coordinate arguments: `xy` (the point being pointed to) and `xytext` (where the label text itself is placed).

**Points to note:**
- `arrowprops=dict(arrowstyle='->')` is the simplest way to draw a clean directional arrow.
- Annotating the exact maximum (found using `np.argmax()`) automatically adapts if the underlying data changes.

**Output:**

![Q1 Output](./Output/Day6_q1.png)

---

## Q2 — Free-Floating Text with `plt.text()`

**Theory:**
- `plt.text(x, y, "label")` places text at an exact coordinate on the plot — unlike `annotate()`, it does not draw an arrow, making it suited for general labels rather than pointing to a specific value.
- Useful for adding context, callouts, or descriptive notes anywhere within the plotting area.

**Points to note:**
- Text color, font size, and font weight can all be customized to make the label stand out or blend in as needed.
- Positioning requires some trial and error since `plt.text()` doesn't automatically avoid overlapping with plotted data.

**Output:**

![Q2 Output](./Output/Day6_q2.png)

---

## Q3 — Gridlines: With vs Without

**Theory:**
- `plt.grid()` overlays light reference lines across the plot, aligned with the tick marks — making it easier to read approximate values without hovering or guessing.
- Comparing a chart with and without gridlines side by side clearly shows how much gridlines aid readability, especially for charts with many data points.

**Points to note:**
- Gridlines should be subtle (light color, low opacity) so they support the data rather than compete with it visually.
- `plt.grid(True)` is often enough as a quick default; further customization (color, style) comes later in this section.

**Output:**

![Q3 Output](./Output/Day6_q3_1.png)
![Q3 Output](./Output/Day6_q3_2.png)

---

## Q4 — Custom Tick Labels (Month Names Instead of Numbers)

**Theory:**
- `plt.xticks(positions, labels)` and `plt.yticks(positions, labels)` allow the default numeric tick labels to be replaced with any custom text — such as month names, category names, or formatted values.
- This is essential whenever the underlying data uses numeric indices (e.g., 0-11) but the human-readable meaning is categorical (e.g., "Jan" to "Dec").

**Points to note:**
- The number of custom labels provided must match the number of tick positions, or Matplotlib will raise a mismatch warning/error.
- This technique instantly makes time-series-style data far more intuitive to read.

**Output:**

![Q4 Output](./Output/Day6_q4.png)

---

## Q5 — Style Sheets: `'ggplot'` / `'dark_background'` vs Default

**Theory:**
- `plt.style.use('style_name')` instantly applies a complete visual theme — background color, grid style, font choices, and default color cycle — without manually setting each property.
- `'ggplot'` mimics the popular R visualization library's clean, muted aesthetic; `'dark_background'` flips the theme to a dark canvas with bright plot elements (matching the theme used throughout this repo).

**Points to note:**
- Style sheets are applied globally for the rest of the script until changed again — useful for keeping an entire project visually consistent.
- Comparing the same chart across styles is a fast way to decide which theme best fits a given report or audience.

**Output:**

![Q5 Output](./Output/Day6_q5.png)

---

## Q6 — Real-World: Stock Price Chart with High/Low Annotations

**Theory:**
- A practical financial use case — plotting a stock's price over time and explicitly annotating the highest and lowest points using `plt.annotate()`.
- This is exactly how real trading platforms and financial news charts highlight key price levels.

**Points to note:**
- Both `np.argmax()` and `np.argmin()` are used together here to programmatically find and label both extremes.
- Clear annotation of highs/lows turns a plain price chart into an at-a-glance summary of a stock's recent performance.

**Output:**

![Q6 Output](./Output/Day6_q6.png)

---

## Q7 — Rotated Tick Labels on a Bar Chart

**Theory:**
- When category names are long (e.g., full country or product names), horizontal tick labels can overlap and become unreadable.
- Rotating labels using `plt.xticks(rotation=45)` (or any angle) angles the text so each label gets more effective horizontal space without overlapping its neighbors.

**Points to note:**
- 45 degrees is a common, readable default; 90 degrees (fully vertical) is used for extremely long labels or very tight spacing.
- `ha='right'` (horizontal alignment) is often paired with rotation to keep the rotated text neatly aligned under its tick mark.

**Output:**

![Q7 Output](./Output/Day6_q7.png)

---

## Q8 — Custom Grid Style (Dashed, Colored, Transparent)

**Theory:**
- Beyond the basic `plt.grid(True)`, the grid's appearance can be fully customized using `linestyle`, `color`, and `alpha` parameters — e.g., `plt.grid(linestyle='--', color='gray', alpha=0.4)`.
- This allows gridlines to be tuned to match a chart's overall theme rather than using Matplotlib's default solid gray lines.

**Points to note:**
- Dashed gridlines with reduced opacity tend to look more polished and less distracting than solid, fully opaque ones.
- Grid customization is a small detail that meaningfully affects how "finished" a chart looks.

**Output:**

![Q8 Output](./Output/Day6_q8.png)

---

## Q9 — Real-World: Temperature Chart with Multiple Annotations

**Theory:**
- Extending single-point annotation to **multiple points** on the same chart — e.g., labeling both a "Heatwave Day" and a "Coldest Day" on a temperature trend line.
- Demonstrates that `plt.annotate()` can be called as many times as needed within one script, each with its own arrow and label.

**Points to note:**
- Careful placement of each `xytext` position prevents multiple annotations from overlapping each other.
- This kind of multi-point annotation is common in weather reporting and climate data storytelling.

**Output:**

![Q9 Output](./Output/Day6_q9.png)

---

## Q10 — Real-World: Fully Styled Personal Savings Plot

**Theory:**
- The final exercise combines every technique from this section into one complete, polished chart: a custom style sheet, gridlines, annotated peak/dip points, and custom tick labels — applied to a personal, self-tracked dataset (monthly savings over a year).
- This represents the difference between a "first draft" plot and a genuinely presentation-ready one.

**Points to note:**
- Layering multiple styling techniques together (rather than using them in isolation) is how real portfolio-quality charts are built.
- A well-styled personal finance chart like this is a strong, relatable addition to any data-visualization portfolio.

**Output:**

![Q10 Output](./Output/Day6_q10.png)

---

<div align="center">

## 🖋️ Matplotlib Interface

### *Crafted & Coded by*

# **Sudhanshu Dhande**

*B.Tech(AI & ML) | Dr. Babasaheb Ambedkar Technological University, Lonere*

</div>
