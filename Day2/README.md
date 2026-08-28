<div align="center">

# 📊 Day 2 — Line Plot Customization
### *Colors • Styles • Markers • Legends*

![Matplotlib](https://img.shields.io/badge/Matplotlib-Data%20Visualization-11557C?style=for-the-badge&logo=python&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen?style=for-the-badge)
![Day](https://img.shields.io/badge/Challenge-Day%202%2Fx-orange?style=for-the-badge)



*A hands-on practice log exploring how to style and customize line plots in Matplotlib — moving beyond default plots into fully controlled, presentation-ready visualizations.*

</div>

---

## 📘 Overview

On Day 2 of this Matplotlib learning journey, the focus shifted from just plotting data to **controlling how it looks**. This day covers the core visual customization tools Matplotlib provides for line plots:

- Setting custom **colors** (named colors and hex codes)
- Applying different **line styles** (solid, dashed, dotted, dash-dot)
- Adjusting **line width** for emphasis
- Adding **markers** to highlight individual data points
- Combining all styling options together into one custom line
- Comparing multiple data series on the same axes
- Positioning the **legend** correctly for readability
- Applying everything to real, practical datasets

Each question below is solved in its own script, and every plot is saved as an image inside the `Output/` folder so the results are visible directly from this README.

---

## 🗂️ Folder Structure

```
Day2/
├── Q1_practice.py
├── Q2_practice.py
├── Q3_practice.py
├── Q4_practice.py
├── Q5_practice.py
├── Q6_practice.py
├── Q7_practice.py
├── Q8_practice.py
├── Output/
│   ├── Day2_q1.png
│   ├── Day2_q2.png
│   ├── Day2_q3.png
│   ├── Day2_q4.png
│   ├── Day2_q5.png
│   ├── Day2_q6_1.png
│   ├── Day2_q6_2.png
│   ├── Day2_q6_3.png
│   ├── Day2_q7.png
│   └── Day2_q8.png
└── README.md
```

---

## ❓ Questions Covered (Day 2)

Below is the original list of practice questions this day is based on:

1. Create a line plot in which the line color is set to **red** using a named color, and create a second plot where the same color is set using its **hex code** (`'#FF5733'`).
2. Using the `linestyle` parameter, create a plot with **4 different lines** on the same data — solid (`'-'`), dashed (`'--'`), dotted (`':'`), and dash-dot (`'-.'`).
3. Change the `linewidth` parameter to show the visual difference between a **thin line** (`width=1`) and a **thick line** (`width=4`).
4. Using the `marker` parameter, create a plot showing **circle** (`'o'`), **square** (`'s'`), and **triangle** (`'^'`) markers on different lines.
5. Combine **color, linestyle, linewidth, and marker** all together in a single plot to create one fully custom-styled line.
6. Using the `loc` parameter of `plt.legend()`, try **4 different legend positions** (`'upper right'`, `'lower left'`, `'best'`, etc.) and observe the difference.
7. Take a dataset (e.g., marks of 2 students across 5 subjects) and plot both on a single line chart for comparison, using different colors/markers along with a legend.
8. Think of your own real-life dataset (e.g., weekly expenses across two months) and create a **fully customized comparison line plot** — with color, linestyle, marker, linewidth, and legend all included.

---

## 🧩 Practice Questions & Outputs

### Q1. Setting Line Color — Named Color vs Hex Code
- A line plot was created with the color set using a **named color** (`color='red'`).
- A second plot was created using the exact same data, but the color was set using a **hex code** (`color='#FF5733'`).
- **Key takeaway:** Named colors are quick and readable for common colors, while hex codes give precise control over the exact shade — useful when matching a specific brand or design palette.

![Q1 Output](./Output/Day2_q1.png)

---

### Q2. Exploring Line Styles
The same dataset was plotted four times, once for each available line style:
- `'-'` → Solid line
- `'--'` → Dashed line
- `':'` → Dotted line
- `'-.'` → Dash-dot line

- **Key takeaway:** When multiple lines share the same color, line style becomes an important way to visually separate them without relying on color alone (which also helps accessibility for colorblind viewers).

![Q2 Output](./Output/Day2_q2.png)

---

### Q3. Comparing Line Width
Two versions of the same line were plotted with different `linewidth` values:
- `linewidth=1` → A thin, subtle line
- `linewidth=4` → A thick, bold line

- **Key takeaway:** Thicker lines draw more visual attention and are useful for emphasizing an important trend, while thinner lines work well for secondary or background data.

![Q3 Output](./Output/Day2_q3.png)

---

### Q4. Using Different Markers
Three separate lines were plotted using different marker shapes on the same type of data:
- `'o'` → Circle marker
- `'s'` → Square marker
- `'^'` → Triangle marker

- **Key takeaway:** Markers highlight the exact data points along a line, which is especially useful when the data is discrete (e.g., measured at specific intervals) rather than continuous.

![Q4 Output](./Output/Day2_q4.png)

---

### Q5. Combining All Styling Options
All the customization options from the previous questions were combined into a single line:
- Custom color
- Custom line style
- Custom line width
- Custom marker

- **Key takeaway:** In real projects, styling options are rarely used in isolation — combining them is what produces a polished, professional-looking chart that matches a specific design or theme.

![Q5 Output](./Output/Day2_q5.png)

---

### Q6. Legend Positioning with `loc`
The `loc` parameter of `plt.legend()` was tested with several different values to observe how it affects the placement of the legend box:
- `'upper right'`
- `'lower left'`
- `'best'` (Matplotlib automatically chooses the least-overlapping position)

- **Key takeaway:** Legend placement directly affects readability — if placed carelessly, it can overlap important parts of the chart. The `'best'` option is a safe default in most situations since it avoids the plotted data automatically.

![Q6 Output 1 — upper right](./Output/Day2_q6_1.png)
![Q6 Output 2 — lower left](./Output/Day2_q6_2.png)
![Q6 Output 3 — best](./Output/Day2_q6_3.png)

---

### Q7. Comparing Two Students' Marks
Marks of two students across 5 subjects were plotted on the same axes using:
- Different colors for each student
- Different markers for each student
- A legend to clearly label which line belongs to which student

- **Key takeaway:** This is a very common real-world visualization pattern — comparing two entities across the same set of categories on a single chart for easy visual comparison.

![Q7 Output](./Output/Day2_q7.png)

---

### Q8. Real-Life Application — Weekly Expenses Comparison
A practical, self-chosen dataset (weekly expenses across two months) was visualized using a fully customized comparison line plot, combining:
- Distinct colors for each month
- Distinct line styles
- Markers on each data point
- Adjusted line width
- A clear legend

- **Key takeaway:** This question ties together everything learned on Day 2 — color, style, width, markers, and legend — into one complete, real-world-style chart.

![Q8 Output](./Output/Day2_q8.png)

---

## 📝 Notes
- Every script follows the same save pattern so charts are both displayed and stored:

```python
plt.savefig("Output/Day2_qN.png", dpi=150, bbox_inches="tight")
plt.show()
```

---

<div align="center">

### ✍️ Author
**Sudhanshu Dhande**

*B.Tech  (AI & ML) | Dr. Babasaheb Ambedkar Technological University, Lonere*

⬅️ [Back to Main Roadmap](../README.md)


</div>
