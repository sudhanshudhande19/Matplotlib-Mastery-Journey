<div align="center">

# 📊 Day 1 — Matplotlib Basics
### *Foundation of Visualization: Figure, Axes & pyplot*

![Day 1](https://img.shields.io/badge/Day-1-2ea44f?style=for-the-badge)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Basics-1a5fb4?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-facc15?style=for-the-badge)

*Part of the [Matplotlib Mastery Journey](../README.md)*

</div>

---

## 🎯 Topic Summary

Day 1 covers the **foundation of Matplotlib** — how the library represents a visualization internally, and how the most basic plotting functions work.

**Core Theory:**
- Matplotlib builds every visual around two core objects: the **Figure** (the entire canvas/window) and the **Axes** (the actual plotting area where data is drawn).
- The `pyplot` module (`import matplotlib.pyplot as plt`) provides a quick, state-based interface to create and manage these objects without manually handling them every time.
- `plt.plot(x, y)` is the fundamental function for drawing line plots — it takes x-coordinates and y-coordinates and connects them with a line.
- Every good plot needs **context**: a title (`plt.title()`), axis labels (`plt.xlabel()`, `plt.ylabel()`), and — when there are multiple data series — a legend (`plt.legend()`).
- `plt.show()` renders the figure window; in notebooks it's often optional, but in scripts it's required to actually display the plot.

---

## ✅ Questions Solved

| # | Question | Status |
|---|----------|--------|
| Q1 | Basic line plot with sample data | ✔️ Done |
| Q2 | Adding title, xlabel & ylabel | ✔️ Done |
| Q3 | Plotting sin(x) curve using NumPy | ✔️ Done |
| Q4 | Two data series (sin & cos) with legend | ✔️ Done |
| Q5 | Student marks visualization across subjects | ✔️ Done |
| Q6 | Custom dataset — personal line plot practice | ✔️ Done |

---

## Q1 — Basic Line Plot

**Task:** Create a simple line plot using `x = [1, 2, 3, 4, 5]` and `y = [2, 4, 6, 8, 10]`.

**Concept Applied:**
- `plt.plot()` connects each (x, y) pair with a straight line by default.
- This is the simplest possible entry point into Matplotlib — no customization, just raw data visualization.

**Output:**

![Q1 Output](./Output/Day1_q1.png)

---

## Q2 — Adding Title, X-Label & Y-Label

**Task:** Extend the Q1 plot by adding a title and axis labels for readability.

**Concept Applied:**
- `plt.title()` gives the plot a heading.
- `plt.xlabel()` and `plt.ylabel()` describe what each axis represents — essential for any plot meant to be shared or understood by others.

**Output:**

![Q2 Output](./Output/Day1_q2.png)

---

## Q3 — Plotting sin(x) Curve

**Task:** Use NumPy to generate a range of x-values and plot the `sin(x)` curve.

**Concept Applied:**
- `np.linspace(start, stop, num)` generates evenly spaced points — ideal for smooth mathematical curves.
- Matplotlib plots any NumPy array directly, since it's built to work seamlessly with NumPy.

**Output:**

![Q3 Output](./Output/Day1_q3.png)

---

## Q4 — Two Data Series with Legend

**Task:** Plot `sin(x)` and `cos(x)` on the same axes and label them using a legend.

**Concept Applied:**
- Multiple `plt.plot()` calls before `plt.show()` draw on the **same** axes, allowing direct comparison.
- The `label` parameter inside `plt.plot()` feeds into `plt.legend()`, which then displays a key identifying each line.

**Output:**

![Q4 Output](./Output/Day1_q4.png)

---

## Q5 — Student Marks Visualization

**Task:** Plot 5 subjects on the x-axis (by name) against their marks on the y-axis.

**Concept Applied:**
- Matplotlib accepts categorical (text) values directly on the x-axis, not just numbers.
- This is a common real-world use case — comparing named categories against a numeric measure.

**Output:**

![Q5 Output](./Output/Day1_q5.png)

---

## Q6 — Custom Dataset Practice

**Task:** Pick a personal dataset (e.g., weekly temperature or daily steps) and plot it with a title, labels, and legend.

**Concept Applied:**
- Applying everything learned so far — plotting, titling, labeling, and legends — to a self-chosen, real-world-style dataset reinforces the full workflow end-to-end.

**Output:**

![Q6 Output](./Output/Day1_q6.png)

---

## 📁 Day 1 Folder Structure

```
Day1/
├── Q1_practice.py
├── Q2_practice.py
├── Q3_practice.py
├── Q5_practice.py
├── Q9_practice.py
├── Q10_practice.py
├── Output/
│   ├── Day1_q1.png
│   ├── Day1_q2.png
│   ├── Day1_q3.png
│   ├── Day1_q4.png
│   ├── Day1_q5.png
│   └── Day1_q6.png
└── README.md   ← (this file)
```

---

<div align="center">

### 🖋️ Day 1 — Matplotlib Interface

**Sudhanshu Dhande**
*B.Tech CSE (AI & ML) | Dr. Babasaheb Ambedkar Technological University, Lonere*

⬅️ [Back to Main Roadmap](../README.md)

</div>