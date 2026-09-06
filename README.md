<div align="center">

![Matplotlib Mastery Journey Banner](./banner.svg)

# 📊 Matplotlib Mastery Journey

![Python Visualization](https://img.shields.io/badge/Python%20Visualization-1f6f43?style=for-the-badge)
![9-Day Learning Challenge](https://img.shields.io/badge/9--Day%20Learning%20Challenge-1a5fb4?style=for-the-badge)

**📈 Learn • Practice • Visualize • Build Projects • Push to GitHub**

*Beginner → Advanced Matplotlib Roadmap for Data Science & AI*

</div>

---

## 👤 Author

<table>
<tr>
<td width="120" align="center">🧑‍💻</td>
<td>

### Sudhanshu Dhande
![B.Tech AI Student](https://img.shields.io/badge/B.Tech%20AI%20Student-2ea44f?style=flat-square)
![Python Learner](https://img.shields.io/badge/Python%20Learner-0969da?style=flat-square)

**Artificial Intelligence • Data Science • Machine Learning • Deep Learning • Generative AI**

> *"Every plot tells a story. My goal is to transform raw data into meaningful visual insights through Python and AI."*

📱 **Currently Learning:** `NumPy → Pandas → Matplotlib → Scikit-learn → Deep Learning → LLMs`

</td>
</tr>
</table>

---

## 📦 Repository

![matplotlib-mastery-journey](https://img.shields.io/badge/-matplotlib--mastery--journey-1a1a1a?style=for-the-badge&logo=github&logoColor=2ea44f&labelColor=1a1a1a)

---

## 🗓️ Roadmap Overview

| Day | Topic | Focus Area |
|-----|-------|------------|
| [Day 1](#-day-1--matplotlib-basics--foundation-of-visualization) | Matplotlib Basics — Foundation of Visualization | Figure, Axes & pyplot |
| [Day 2](#-day-2--line-plot-customization) | Line Plot Customization | Colors, Styles, Markers |
| [Day 3](#-day-3--bar-charts--histograms) | Bar Charts & Histograms | Categorical & Frequency Data |
| [Day 4](#-day-4--scatter-plots--pie-charts) | Scatter & Pie Charts | Relationships & Proportions |
| [Day 5](#-day-5--subplots--figure-management) | Subplots & Figure Management | Multiple Plots, Grid Layouts |
| [Day 6](#-day-6--styling-annotations--ticks) | Styling, Annotations & Ticks | Presentation-Ready Plots |
| [Day 7](#-day-7--object-oriented-api--saving-figures) | Object-Oriented API | fig/ax Approach, Saving Figures |
| [Day 8](#-day-8--stack-plot) | Stack Plot | Layered Area Charts Over Time |
| [Day 9](#-day-9--mini-project) | Mini Project | Real Dataset Visualization |

---

### ![Day 1](https://img.shields.io/badge/Day-1-2ea44f?style=flat-square) Day 1 — Matplotlib Basics — Foundation of Visualization

Learn how Matplotlib works internally and understand the relationship between **Figure**, **Axes**, and **pyplot**.

<p align="center"><img src="./charts/day1_chart.png" width="550" alt="Day 1 - Basic Line Plot"></p>

**Theory:**
- Matplotlib is a Python library used for creating static, animated, and interactive visualizations.
- It works on top of NumPy arrays and integrates smoothly with pandas DataFrames.
- The most common entry point is the `pyplot` module, imported conventionally as `import matplotlib.pyplot as plt`.

**Key Concepts:**
- **Figure**: The overall window/canvas that holds everything — think of it as the entire "page" your plot lives on.
- **Axes**: The actual plotting area inside a figure where data is drawn (a figure can contain multiple axes).
- **`plt.plot()`**: The core function to draw line plots from x and y data.
- **Labels & Titles**: `plt.xlabel()`, `plt.ylabel()`, `plt.title()` add context to a plot.
- **Legend**: `plt.legend()` identifies multiple data series on the same plot.
- **`plt.show()`**: Renders the plot window.

**Practice Focus:** Draw simple line plots, add titles/labels, and understand the figure-axes relationship.

---

### ![Day 2](https://img.shields.io/badge/Day-2-2ea44f?style=flat-square) Day 2 — Line Plot Customization

Master how to control the visual identity of a line plot — color, style, thickness, and markers.

<p align="center"><img src="./charts/day2_chart.png" width="550" alt="Day 2 - Line Plot Customization"></p>

**Theory:**
- A plot's visual clarity depends heavily on customization — raw plots are rarely presentation-ready.
- Matplotlib gives fine control over every visual element of a line.

**Key Concepts:**
- **Color**: Set via `color` parameter — named colors (`'red'`), hex codes (`'#FF5733'`), or shorthand (`'r'`).
- **Linestyle**: Controls the line pattern — solid (`'-'`), dashed (`'--'`), dotted (`':'`), dash-dot (`'-.'`).
- **Linewidth**: Controls thickness via `linewidth` or `lw`.
- **Markers**: Symbols at data points — circle (`'o'`), square (`'s'`), triangle (`'^'`), etc.
- **Multiple Lines**: Plotting several `plt.plot()` calls on the same axes to compare data series.
- **Legend Placement**: Using `loc` parameter to position legends (`'upper right'`, `'best'`, etc.)

**Practice Focus:** Recreate the same data with different color/style/marker combinations; plot multiple lines together with a legend.

---

### ![Day 3](https://img.shields.io/badge/Day-3-2ea44f?style=flat-square) Day 3 — Bar Charts & Histograms

Compare categories and visualize the distribution of numerical data.

<p align="center"><img src="./charts/day3_chart.png" width="650" alt="Day 3 - Bar Charts & Histograms"></p>

**Theory:**
- **Bar charts** are used to compare categorical data (discrete categories vs values).
- **Histograms** show the distribution/frequency of continuous numerical data by grouping it into bins.
- These are two of the most commonly used chart types in real-world data analysis.

**Key Concepts:**
- **`plt.bar()`**: Vertical bar chart — good for comparing quantities across categories.
- **`plt.barh()`**: Horizontal bar chart — useful when category names are long.
- **Bin size (`bins` parameter in `plt.hist()`)**: Controls how data is grouped; affects the shape/readability of the distribution.
- **Grouped/Stacked Bars**: Comparing multiple categories side-by-side or stacked on top of each other.
- **Color-coding**: Differentiating categories visually using different bar colors.

**Practice Focus:** Compare sample data (like marks of students, sales by region) using bar charts; visualize a numeric dataset's distribution using histograms.

---

### ![Day 4](https://img.shields.io/badge/Day-4-2ea44f?style=flat-square) Day 4 — Scatter Plots & Pie Charts

Explore relationships between variables and proportions within a whole.

<p align="center"><img src="./charts/day4_chart.png" width="650" alt="Day 4 - Scatter Plots & Pie Charts"></p>

**Theory:**
- **Scatter plots** reveal the relationship (correlation) between two continuous variables — each point represents one observation.
- **Pie charts** show proportions of a whole — best used when there are few categories (ideally under 6-7).

**Key Concepts:**
- **`plt.scatter()`**: Plots individual data points; parameters like `s` (size) and `c` (color) can encode extra dimensions of data.
- **Correlation Patterns**: Positive, negative, or no correlation can be visually identified from scatter spread.
- **`plt.pie()`**: Draws pie slices; `autopct` shows percentage values, `explode` highlights a slice.
- **When NOT to use pie charts**: Too many categories make them unreadable — bar charts are often a better alternative.

**Practice Focus:** Plot relationships between two variables (e.g., study hours vs marks); create pie charts for proportion-based data (e.g., market share).

---

### ![Day 5](https://img.shields.io/badge/Day-5-2ea44f?style=flat-square) Day 5 — Subplots & Figure Management

Arrange multiple plots together in a single, well-organized figure.

<p align="center"><img src="./charts/day5_chart.png" width="550" alt="Day 5 - Subplots & Figure Management"></p>

**Theory:**
- Real-world reports often need multiple plots shown together for comparison — this is where subplots come in.
- Matplotlib allows arranging plots in a grid layout within a single figure.

**Key Concepts:**
- **`plt.subplots(nrows, ncols)`**: Creates a grid of axes within one figure, returning `fig` and `ax` objects.
- **Indexing Axes**: Accessing individual subplots via `ax[0]`, `ax[1][0]`, etc., depending on grid shape.
- **`figsize` parameter**: Controls the overall size of the figure (width, height in inches).
- **`dpi` (dots per inch)**: Controls resolution/sharpness of the figure — important for high-quality exports.
- **`plt.tight_layout()`**: Automatically adjusts spacing so subplots don't overlap.

**Practice Focus:** Create a 2x2 grid of different chart types (line, bar, scatter, histogram) in one figure.

---

### ![Day 6](https://img.shields.io/badge/Day-6-2ea44f?style=flat-square) Day 6 — Styling, Annotations & Ticks

Polish your plots into presentation-ready, professional visuals.

<p align="center"><img src="./charts/day6_chart.png" width="550" alt="Day 6 - Styling, Annotations & Ticks"></p>

**Theory:**
- Beyond basic plotting, professional visualizations need polish — annotations to highlight key points, custom gridlines, and consistent themes.

**Key Concepts:**
- **`plt.annotate()`**: Adds text pointing to a specific data point, often with an arrow — useful for highlighting peaks/dips.
- **`plt.text()`**: Places free-floating text anywhere on the plot.
- **Gridlines (`plt.grid()`)**: Improves readability by adding background reference lines.
- **Custom Ticks (`plt.xticks()`, `plt.yticks()`)**: Controls what values/labels appear on the axes.
- **Style Sheets (`plt.style.use()`)**: Pre-built themes like `'ggplot'`, `'seaborn'`, `'dark_background'` for quick professional looks.

**Practice Focus:** Take a previous plot and enhance it — add annotations for max/min values, apply a style theme, customize tick labels.

---

### ![Day 7](https://img.shields.io/badge/Day-7-2ea44f?style=flat-square) Day 7 — Object-Oriented API & Saving Figures

Move from the simple pyplot style to the more powerful object-oriented approach.

<p align="center"><img src="./charts/day7_chart.png" width="550" alt="Day 7 - Object-Oriented API"></p>

**Theory:**
- Matplotlib has two interfaces: the simpler **pyplot (state-based) interface** used so far, and the more powerful **object-oriented (OO) interface** using explicit `fig` and `ax` objects.
- The OO approach is preferred for complex plots and production code because it gives precise control over each element.

**Key Concepts:**
- **`fig, ax = plt.subplots()`**: The standard entry point for the OO approach.
- **`ax.plot()`, `ax.set_title()`, `ax.set_xlabel()`**: Equivalent OO methods replacing `plt.plot()`, `plt.title()`, etc.
- **Why OO matters**: When working with multiple subplots, the OO approach avoids ambiguity about which axes is being modified.
- **Saving Figures (`fig.savefig()`)**: Exports the plot as PNG/JPG/PDF/SVG with control over resolution (`dpi`) and bounding box (`bbox_inches='tight'`).

**Practice Focus:** Rebuild 2-3 earlier plots using the OO approach instead of pyplot; save final figures as image files.

---

### ![Day 8](https://img.shields.io/badge/Day-8-2ea44f?style=flat-square) Day 8 — Stack Plot

Visualize how multiple categories combine and evolve together over time using layered area charts.

<p align="center"><img src="./charts/day8_chart.png" width="600" alt="Day 8 - Stack Plot"></p>

**Theory:**
- A stack plot (`plt.stackplot()`) shows multiple data series stacked on top of one another, where the total height at any point represents the combined sum of all series.
- It's especially useful for time-series data where both individual contributions and the overall trend/total matter.
- Unlike a stacked bar chart (discrete categories), a stack plot shows continuous, layered area over a continuous axis like time.

**Key Concepts:**
- **`plt.stackplot(x, y1, y2, y3, labels=[...])`**: The core function — accepts multiple y-series stacked in the order provided.
- **Colors**: Passed via the `colors` parameter as a list, one per layer.
- **Legend**: Since `stackplot()` labels aren't always shown by default in a legend automatically, `labels=[...]` combined with `ax.legend()` is used to display them.
- **`baseline` parameter**: Controls how the stack is anchored — `'zero'` (default), `'wiggle'`, or `'sym'` — changing the visual shape of the stack.
- **Stack Plot vs Stacked Bar Chart**: Stack plots are for continuous/trend data; stacked bar charts are for discrete categories.

**Practice Focus:** Visualize a company's revenue breakdown by product line over several quarters, or a personal time/expense breakdown over a period, using a stack plot.

---

### ![Day 9](https://img.shields.io/badge/Day-9-2ea44f?style=flat-square) Day 9 — Mini Project

Apply everything learned to a real-world dataset.

<p align="center"><img src="./charts/day9_chart.png" width="650" alt="Day 9 - Mini Project Dashboard"></p>

**Theory:**
- The final step of learning any visualization library is applying it to a real dataset — this consolidates everything learned into a practical, portfolio-worthy piece of work.

**Project Idea:** Visualize a real-world dataset (e.g., student marks, sales data, or weather data) using a combination of:
- Line plots for trends over time
- Bar charts for category comparisons
- Histograms for distribution analysis
- Subplots to present multiple insights in one dashboard-style figure

**Deliverables:**
- A Python script/notebook with the complete analysis
- Final polished figure(s) saved as image files
- A short write-up explaining the insights drawn from the visualizations

---

## 📁 Suggested Folder Structure

```
matplotlib-mastery-journey/
├── day1/
│   ├── day1_practice.py
│   └── README.md
├── day2/
│   ├── day2_practice.py
│   └── README.md
├── day3/
│   ├── day3_practice.py
│   └── README.md
├── day4/
│   ├── day4_practice.py
│   └── README.md
├── day5/
│   ├── day5_practice.py
│   └── README.md
├── day6/
│   ├── day6_practice.py
│   └── README.md
├── day7/
│   ├── day7_practice.py
│   └── README.md
├── day8-stack-plot/
│   ├── day8_practice.py
│   └── README.md
├── day9-mini-project/
│   ├── project.py
│   ├── output_figures/
│   └── README.md
├── charts/
│   ├── day1_chart.png
│   ├── day2_chart.png
│   ├── day3_chart.png
│   ├── day4_chart.png
│   ├── day5_chart.png
│   ├── day6_chart.png
│   ├── day7_chart.png
│   ├── day8_chart.png
│   └── day9_chart.png
├── banner.svg
└── README.md   ← (this file)
```

---

<div align="center">

## 🖋️ Matplotlib Interface

### *Crafted & Coded by*

# **Sudhanshu Dhande**

*B.Tech (AI & ML) | Dr. Babasaheb Ambedkar Technological University, Lonere*

</div>