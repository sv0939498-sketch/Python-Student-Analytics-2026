# Student Performance Data Analysis

## Objective
Analyze student marks using Python, NumPy, Pandas, and Matplotlib.

## Files
- `student_performance.csv` — sample dataset (10 students)
- `student_analysis.py` — complete Python analysis
- `Student_Performance_Analysis.ipynb` — Google Colab/Jupyter notebook

## How to run in Google Colab
1. Open Google Colab and create a new notebook.
2. Upload `student_performance.csv` and `Student_Performance_Analysis.ipynb`.
3. Open the notebook and run all cells from top to bottom.

## How to run locally
Install dependencies:
```bash
pip install pandas numpy matplotlib
```
Keep `student_performance.csv` and `student_analysis.py` in the same folder, then run:
```bash
python student_analysis.py
```

## Analysis rules
- Average = mean of available Maths, Science, and English marks. Missing marks are ignored.
- Grades: A (90–100), B (80–89.99), C (70–79.99), D (60–69.99), F (below 60).
- Result: Pass when average is at least 40; otherwise Fail. This is a project assumption, not an official college pass rule.

## Outputs
The script creates:
- `average_marks.png`
- `grade_distribution.png`
- `subject_averages.png`
- `student_performance_analysis.csv`
