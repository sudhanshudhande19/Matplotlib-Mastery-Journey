<div align="center">

![Day 5 Banner](./banner_day5.svg)

# 🗂️ Day 5 — Subplots & Figure Management

*Grid Layouts • Dashboards • figsize • dpi • Shared Axes*

![Matplotlib](https://img.shields.io/badge/-MATPLOTLIB-1a1a1a?style=for-the-badge)
![Data Visualization](https://img.shields.io/badge/DATA%20VISUALIZATION-1a5fb4?style=for-the-badge)
![Python](https://img.shields.io/badge/PYTHON-374151?style=for-the-badge)
![3.x](https://img.shields.io/badge/3.X-0969da?style=for-the-badge)
![Status](https://img.shields.io/badge/STATUS-1a1a1a?style=for-the-badge)
![In Progress](https://img.shields.io/badge/IN%20PROGRESS-d97706?style=for-the-badge)
![Challenge](https://img.shields.io/badge/CHALLENGE-1a1a1a?style=for-the-badge)
![Day 5/8](https://img.shields.io/badge/DAY%205%2F8-ea580c?style=for-the-badge)

*A hands-on practice log exploring how to combine multiple plots into a single figure — building real dashboards using subplot grids, shared axes, custom sizing, and resolution control.*

</div>

---

## 🔷 Overview

On Day 5 of this Matplotlib learning journey, the focus shifted from single charts to **combining multiple charts into one organized figure** — the foundation of every real dashboard:

- Creating **subplot grids** using `plt.subplots(nrows, ncols)`
- Combining **different chart types** (line, bar, scatter, histogram, pie) inside one figure
- Controlling overall figure size using `figsize`
- Fixing overlapping titles/labels using `plt.tight_layout()`
- Building **real-world style dashboards** (business, sports, personal tracking)
- Sharing axes across subplots using `sharex` / `sharey`
- Controlling exported image resolution using `dpi`
- Creating **irregular layouts** using `subplot2grid()` / `gridspec`

Each question below is solved in its own script, and every plot is saved as an image inside the `Output/` folder so the results are visible directly from this README.

---

## Q1 — 1x2 Subplot Grid (Line + Bar)

**Theory:**
- `plt.subplots(nrows, ncols)` creates a grid of `Axes` objects inside a single `Figure`, returned together as `fig, ax`.
- With `plt.subplots(1, 2)`, `ax` becomes an array of 2 axes — accessed as `ax[0]` (left) and `ax[1]` (right).
- Each axes object behaves like an independent plotting area — calling `.plot()` or `.bar()` on it only affects that specific subplot.

**Points to note:**
- This is the simplest possible multi-plot layout — a great starting point before moving to more complex grids.
- Each subplot can have its own title, labels, and even its own chart type, as done here (line vs bar).

**Output:**

![Q1 Output](./Output/Day5_q1.png)

---

## Q2 — 2x2 Grid with 4 Different Chart Types

**Theory:**
- `plt.subplots(2, 2)` returns a 2D array of axes, indexed as `ax[row][col]` (e.g., `ax[0][0]`, `ax[1][1]`).
- Combining line, bar, scatter, and histogram charts in one figure demonstrates how a single dashboard can tell a much richer story than any one chart alone.

**Points to note:**
- Each subplot is independent — data, colors, and styling can be completely different from its neighbors.
- This 2x2 pattern is one of the most common dashboard layouts used in real reporting tools.

**Output:**

![Q2 Output](./Output/Day5_q2.png)

---

## Q3 — Comparing `figsize`: Large vs Small Figure

**Theory:**
- The `figsize` parameter (passed as `figsize=(width, height)` in inches) controls the overall physical size of the entire figure — not just one subplot, but the whole canvas.
- A larger figure (e.g., `figsize=(12, 8)`) gives more room for labels, legends, and detail, and is better suited for reports or presentations.
- A smaller figure (e.g., `figsize=(4, 3)`) is compact and works well for thumbnails, previews, or space-constrained layouts — but can cause text/labels to feel cramped or overlapping.

**Points to note:**
- The same data and chart type were plotted twice here — only `figsize` was changed — to isolate exactly how figure size affects readability.
- Choosing the right `figsize` is often a balance between how much detail is needed and where the final image will be displayed (screen, print, slide, README).

**Outputs:**

![Q3 Output 1 — Large Figure](./Output/Day5_q3_1.png)

![Q3 Output 2 — Small Figure](./Output/Day5_q3_2.png)

---

## Q4 — Fixing Overlap with `plt.tight_layout()` (Before vs After)

**Theory:**
- When multiple subplots are placed close together, their titles, axis labels, and tick labels can visually overlap or get cut off at the figure edges.
- `plt.tight_layout()` automatically adjusts the spacing between subplots and the figure border to eliminate this overlap, without needing manual trial and error.

**Points to note:**
- Comparing the "before" (no `tight_layout()`) and "after" versions makes the improvement immediately obvious.
- `tight_layout()` is a simple, one-line habit that should be applied to almost every multi-subplot figure.

**Output:**

![Q4 Output](./Output/Day5_q4.png)

---

## Q5 — Real-World: Business Dashboard (Revenue, Expenses, Profit Margin)

**Theory:**
- A practical business analytics use case — combining a **line chart** (monthly revenue trend), a **bar chart** (expenses by category), and a **histogram** (profit margin distribution) into a single 1x3 dashboard.
- This mirrors how real financial dashboards present multiple related metrics side by side for quick executive-level review.

**Points to note:**
- Each subplot answers a different business question, but together they form one coherent financial snapshot.
- Consistent color themes across subplots (even though chart types differ) help the dashboard feel like one unified report.

**Output:**

![Q5 Output](./Output/Day5_q5.png)

---

## Q6 — Shared X-Axis: Temperature & Humidity (`sharex=True`)

**Theory:**
- The `sharex=True` parameter (used inside `plt.subplots()`) links the x-axis across multiple stacked subplots — panning/zooming or simply aligning ticks on one subplot automatically aligns all of them.
- This is ideal when two or more variables are measured over the **same time period** (e.g., temperature and humidity recorded on the same days).

**Points to note:**
- Shared axes remove the need to repeat x-axis labels on every subplot, reducing visual clutter.
- Stacked subplots with a shared x-axis are a very common pattern in scientific and weather-data visualization.

**Output:**

![Q6 Output](./Output/Day5_q6.png)

---

## Q7 — Controlling Export Resolution with `dpi`

**Theory:**
- `dpi` (dots per inch) controls how many pixels are packed into each inch of the exported image — higher `dpi` means a sharper, higher-resolution image, but also a larger file size.
- `dpi` can be set both when creating the figure (`plt.figure(dpi=150)`) and separately when saving it (`plt.savefig(..., dpi=300)`).

**Points to note:**
- Low `dpi` (e.g., 72) is fine for quick previews or web thumbnails; high `dpi` (e.g., 300) is preferred for print-quality or zoomed-in presentation use.
- For a GitHub README, `dpi=150` is usually a good balance between image sharpness and file size.

**Output:**

![Q7 Output](./Output/Day5_q7.png)

---

## Q8 — Irregular Layout with `subplot2grid()` / `gridspec`

**Theory:**
- Not all dashboards need a perfectly even grid — `plt.subplot2grid()` or `matplotlib.gridspec.GridSpec` allow subplots of **different sizes** to be arranged within the same figure.
- A common pattern: one large, prominent plot on top (e.g., an overall trend) with two smaller supporting plots below it.

**Points to note:**
- `gridspec` is generally the more flexible and modern approach for complex, irregular layouts.
- This technique is what powers most professional-looking dashboards, where not every metric deserves equal visual space.

**Output:**

![Q8 Output](./Output/Day5_q8.png)

---

## Q9 — Real-World: Cricket Team Performance Dashboard

**Theory:**
- A relatable sports analytics dashboard combining a **bar chart** (last 5 match scores), a **line chart** (run rate over an innings), and a **pie chart** (win/loss ratio) — three completely different chart types working together in one figure.
- Demonstrates that subplot dashboards aren't limited to one "type family" (e.g., all bar charts) — they can mix categorical, trend, and proportional data freely.

**Points to note:**
- The pie chart here doesn't share an axis with the other two (since it isn't x/y based), showing that subplot grids can mix axis-based and non-axis-based charts seamlessly.
- `fig.suptitle()` was used to add one overall dashboard title above all three subplots, tying them together as a single performance summary.

**Output:**

![Q9 Output](./Output/Day5_q9.png)

---

## Q10 — Real-World: Personal 2x2 Weekly Dashboard

**Theory:**
- The final, most complete exercise — a fully personal 2x2 dashboard combining weekly study hours (bar), daily screen time trend (line), subject-wise time distribution (pie), and sleep hours distribution (histogram).
- This consolidates every concept from the day — grid layout, mixed chart types, `figsize`, and `tight_layout()` — into one self-tracked, portfolio-ready dashboard.

**Points to note:**
- Personal dashboards like this are excellent portfolio pieces since they demonstrate both technical skill and the ability to apply it to real, relatable data.
- Keeping a consistent color palette across all 4 subplots (as done throughout this repo) makes the whole dashboard feel like one cohesive, professional report rather than four separate charts.

**Output:**

![Q10 Output](./Output/Day5_q10.png)

---

<div align="center">

## 🖋️ Matplotlib Interface

### *Crafted & Coded by*

# **Sudhanshu Dhande**

*B.Tech (AI & ML) | Dr. Babasaheb Ambedkar Technological University, Lonere*

</div>