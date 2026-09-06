<div align="center">

![Day 7 Banner](./banner_day7.svg)

# 🧩 Day 7 — Object-Oriented API & Saving Figures

*fig / ax Approach • savefig() • PNG • PDF • SVG*

![Matplotlib](https://img.shields.io/badge/-MATPLOTLIB-1a1a1a?style=for-the-badge)
![Data Visualization](https://img.shields.io/badge/DATA%20VISUALIZATION-1a5fb4?style=for-the-badge)
![Python](https://img.shields.io/badge/PYTHON-374151?style=for-the-badge)
![3.x](https://img.shields.io/badge/3.X-0969da?style=for-the-badge)
![Status](https://img.shields.io/badge/STATUS-1a1a1a?style=for-the-badge)
![In Progress](https://img.shields.io/badge/IN%20PROGRESS-d97706?style=for-the-badge)
![Challenge](https://img.shields.io/badge/CHALLENGE-1a1a1a?style=for-the-badge)
![Day 7/9](https://img.shields.io/badge/DAY%207%2F9-ea580c?style=for-the-badge)

*A hands-on practice log exploring Matplotlib's more powerful Object-Oriented (OO) interface — using explicit `fig` and `ax` objects — and exporting finished figures in multiple professional formats.*

</div>

---

## 🔷 Overview

On Day 7 of this Matplotlib learning journey, the focus shifted from the simpler pyplot (state-based) style to the more powerful and precise **Object-Oriented interface**:

- Rebuilding plots using `fig, ax = plt.subplots()` instead of `plt.plot()`
- Using OO methods (`ax.set_title()`, `ax.set_xlabel()`, `ax.legend()`) instead of their pyplot equivalents
- Working with subplot grids where each `ax[i][j]` is styled independently, with zero ambiguity
- Saving figures using `fig.savefig()`, with control over `dpi` and `bbox_inches`
- Exporting the same figure in multiple formats — **PNG**, **PDF**, and **SVG**
- Rebuilding real-world and earlier-day charts entirely in the OO style, as a final consolidation exercise

Each question below is solved in its own script, and every plot is saved as an image inside the `Output/` folder so the results are visible directly from this README.

---

## Q1 — Basic Line Plot Using the OO Approach

**Theory:**
- Matplotlib offers two interfaces: the simpler **pyplot (state-based)** style used in earlier days, and the **Object-Oriented (OO)** style, which works with explicit `Figure` and `Axes` objects.
- `fig, ax = plt.subplots()` creates both objects at once — `fig` represents the entire canvas, while `ax` represents the actual plotting area. Calling `ax.plot()` instead of `plt.plot()` draws directly onto that specific axes object.

**Points to note:**
- The OO approach removes ambiguity about "which axes is currently active" — a common source of bugs in complex, multi-plot pyplot code.
- Visually, the output is identical to the pyplot version — the difference is entirely in how the code is structured and controlled.

**Output:**

![Q1 Output](./Output/Day7_q1.png)

---

## Q2 — Setting Title & Labels the OO Way

**Theory:**
- Every pyplot-style function has a direct OO equivalent: `plt.title()` → `ax.set_title()`, `plt.xlabel()` → `ax.set_xlabel()`, `plt.ylabel()` → `ax.set_ylabel()`.
- These OO methods are called directly on the specific `ax` object being customized, rather than implicitly on "whatever the current active axes is."

**Points to note:**
- This naming convention (`set_` prefix) is consistent across almost all OO customization methods, making the API predictable once learned.
- In single-plot scripts the difference is mostly stylistic, but it becomes essential once multiple subplots are involved.

**Output:**

![Q2 Output](./Output/Day7_q2.png)

---

## Q3 — Independently Styled 2x2 Subplot Grid (OO Approach)

**Theory:**
- With `fig, ax = plt.subplots(2, 2)`, `ax` becomes a 2D array of `Axes` objects — each accessed individually as `ax[0][0]`, `ax[0][1]`, `ax[1][0]`, `ax[1][1]`.
- Because each subplot is its own explicit object, calling `.set_title()`, `.plot()`, or any other method on one subplot has zero effect on the others — there's no risk of accidentally styling the wrong panel.

**Points to note:**
- This is precisely the ambiguity problem the OO approach solves that the pyplot approach struggles with once more than one subplot is involved.
- Looping over `ax.flat` (a flattened view of the grid) is a common pattern for applying the same styling to every subplot at once.

**Output:**

![Q3 Output](./Output/Day7_q3.png)

---

## Q4 — Comparing `ax.legend()` vs `plt.legend()`

**Theory:**
- `ax.legend()` attaches a legend to one specific axes object, while `plt.legend()` applies to whatever axes pyplot currently considers "active."
- In a single-plot script, both behave identically — but `ax.legend()` is the safer, more explicit choice once multiple subplots exist in the same figure.

**Points to note:**
- Using `ax.legend()` consistently (even in simple scripts) builds the habit needed for more complex, multi-subplot dashboards.
- Both accept the same customization parameters (`loc`, `facecolor`, `edgecolor`, etc.) — only the calling object differs.

**Output:**

![Q4 Output](./Output/Day7_q4.png)

---

## Q5 — Saving a Figure with Custom `dpi` (`fig.savefig()`)

**Theory:**
- `fig.savefig("filename.png", dpi=150)` exports the current figure to disk as an image file — the OO equivalent of `plt.savefig()`.
- The `dpi` parameter controls image resolution/sharpness; a higher value produces a crisper but larger file.

**Points to note:**
- Calling `fig.savefig()` (rather than `plt.savefig()`) ensures the *exact* figure object being referenced is the one saved — important when multiple figures exist in a script.
- `dpi=150` is a solid default for README-embedded images; `dpi=300` suits print-quality exports.

**Output:**

![Q5 Output](./Output/Day7_q5.png)

---

## Q6 — `bbox_inches='tight'` — With vs Without

**Theory:**
- By default, `savefig()` may leave excess whitespace around a figure or slightly clip axis labels/titles at the edges.
- Passing `bbox_inches='tight'` tells Matplotlib to automatically crop the saved image to fit the actual content snugly, removing wasted margin.

**Points to note:**
- Comparing both versions (with and without `bbox_inches='tight'`) side by side makes the improvement in framing immediately visible.
- This parameter is especially useful when a figure includes long tick labels, legends, or annotations that extend slightly outside the main plot area.

**Output:**

![Q6 Output](./Output/Day7_q6.png)

---

## Q7 — Exporting the Same Figure as PNG, PDF, and SVG

**Theory:**
- `fig.savefig()` determines the output file format directly from the file extension — `.png`, `.pdf`, or `.svg` — each producing a different kind of file.
- **PNG** is a raster (pixel-based) format, ideal for web/README use. **PDF** is vector-based and print-ready. **SVG** is also vector-based and scales infinitely without quality loss — ideal for further editing or embedding in web pages.

**Points to note:**
- Vector formats (PDF, SVG) are preferred whenever a figure might need to be resized or printed at large scale without pixelation.
- Exporting all three from the same script (just changing the filename extension) demonstrates how flexible `savefig()` really is.

**Output:**

![Q7 Output](./Output/Day7_q7.png)

---

## Q8 — Real-World Bar Chart Rebuilt Entirely in OO Style

**Theory:**
- This question rebuilds a familiar real-world chart (product sales comparison) entirely using OO methods — `ax.bar()`, `ax.set_title()`, custom colors, and `ax.bar_label()` for data labels — with no pyplot-style calls at all.
- Demonstrates that everything learned in earlier days (customization, data labels, real-world data) transfers directly into the OO approach without any loss of functionality.

**Points to note:**
- This is a good checkpoint exercise — if a chart from an earlier day can be fully "translated" into OO style without issue, the OO approach has been properly understood.
- Real production codebases almost always use the OO approach for exactly this reason: predictability at scale.

**Output:**

![Q8 Output](./Output/Day7_q8.png)

---

## Q9 — Saving a Multi-Subplot Dashboard as One High-Resolution Image

**Theory:**
- When a figure contains multiple OO-style subplots (like the dashboards built on Day 5), `fig.savefig()` still saves the **entire figure** — all subplots together — as a single image file.
- Setting a higher `dpi` here matters more than for single plots, since multiple smaller panels need to remain sharp and legible even when the overall image is viewed at full dashboard size.

**Points to note:**
- This is exactly how real dashboard screenshots/exports are generated for reports and presentations — one image, multiple insights.
- Combining `fig.suptitle()` with a high-`dpi` `savefig()` call produces a polished, shareable dashboard image in one step.

**Output:**

![Q9 Output](./Output/Day7_q9.png)

---

## Q10 — Rebuilding an Earlier Real-Life Plot in Full OO Style

**Theory:**
- The final exercise of the day — taking a personal, real-life chart from an earlier day (e.g., Day 6's monthly savings chart) and rebuilding it completely using the OO approach, including annotations, custom ticks, and a style sheet, all through `ax` methods.
- This consolidates the entire day's learning: proving that every technique from Days 1-6 has a direct, equally powerful OO equivalent.

**Points to note:**
- Rebuilding rather than starting fresh reinforces exactly *what changes* (the calling syntax) and *what stays the same* (the underlying customization logic) between pyplot and OO styles.
- The final saved image should look visually identical to the original Day 6 version — confirming that switching interfaces doesn't limit what's possible, only how it's written.

**Output:**

![Q10 Output](./Output/Day7_q10.png)

---

<div align="center">

## 🖋️ Matplotlib Interface

### *Crafted & Coded by*

# **Sudhanshu Dhande**

*B.Tech (AI & ML) | Dr. Babasaheb Ambedkar Technological University, Lonere*

</div>
