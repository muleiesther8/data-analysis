# 📊 Pandas & Matplotlib Data Analysis Assignment

This project demonstrates **data analysis with Pandas** and **visualizations with Matplotlib/Seaborn** in both a **Python script** and a **Jupyter Notebook** format.

---

## 📂 Project Structure
├── main.py # Python script version of the assignment
├── main.ipynb # Jupyter Notebook version of the assignment
├── requirements.txt # Python dependencies
├── README.md # Project instructions and overview

yaml
Copy code

---

## ⚡ Requirements

Make sure you have **Python 3.8+** installed.  
All dependencies are listed in `requirements.txt`.

Install them using:
```bash
pip install -r requirements.txt
Dependencies include:

pandas

matplotlib

seaborn

notebook (classic Jupyter Notebook)

jupyterlab (optional modern interface)

🚀 How to Run
▶️ Running the Python Script
Execute:

bash
Copy code
python main.py
This will run the analysis and generate plots in new windows.

📓 Running the Jupyter Notebook
Launch Jupyter:

bash
Copy code
jupyter notebook
or

bash
Copy code
jupyter lab
Open main.ipynb in your browser.

Run the cells step by step to see the analysis and visualizations inline.

📌 Tasks Completed in Both Versions
Load & Explore Dataset

Load Iris dataset using Pandas/Seaborn

Inspect structure, check missing values, and clean data

Basic Data Analysis

Summary statistics (.describe())

Grouping by categorical column (species)

Observations on patterns in the data

Data Visualization

Line chart (cumulative trends)

Bar chart (category comparisons)

Histogram (distribution)

Scatter plot (relationships)

📝 Notes
If you want to use your own dataset instead of Iris, replace the loading step:

python
Copy code
df = pd.read_csv("your_dataset.csv")
Adjust column names in plots if your dataset differs.

✅ Outcome
By completing this assignment, you will:

Learn how to manipulate and analyze data with Pandas

Gain practice generating statistical insights

Create polished visualizations with Matplotlib & Seaborn

Understand both script execution and notebook-style workflows