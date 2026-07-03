# Data Cleaning & Visualization Project

## 📌 Project Overview

This project demonstrates the process of cleaning, preprocessing, and visualizing a real-world dataset using Python. The Titanic dataset was used to identify and handle missing values, remove duplicates, detect outliers, and generate meaningful visualizations.

The objective is to transform raw data into a clean dataset suitable for analysis while presenting key insights through graphical representations.

---

## 🎯 Objectives

- Load and explore the Titanic dataset
- Handle missing values
- Remove duplicate records
- Detect and remove outliers
- Generate visualizations
- Export the cleaned dataset

---

## 🛠 Technologies Used

- Python
- Pandas
- Matplotlib

---

## 📂 Project Structure

```
Data_cleaning_visualisation/
│
├── dataset/
│   ├── Dataset_titanic.csv
│   └── cleaned_titanic.csv
│
├── visualizations/
│   ├── age_distribution.png
│   ├── correlation_heatmap.png
│   ├── fare_boxplot.png
│   ├── gender_distribution.png
│   └── survival_count.png
│
├── data_cleaning.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🔄 Data Cleaning Steps

- Loaded the Titanic dataset using Pandas.
- Checked the dataset for missing values.
- Filled missing values in the **Age** column using the median.
- Filled missing values in the **Embarked** column using the mode.
- Removed duplicate records.
- Detected and removed outliers using the Interquartile Range (IQR) method.
- Saved the cleaned dataset for further analysis.

---

## 📊 Visualizations Created

The project generates the following visualizations:

- Age Distribution Histogram
- Gender Distribution Bar Chart
- Survival Count Bar Chart
- Fare Boxplot
- Correlation Heatmap

All generated graphs are stored inside the **visualizations/** folder.

---

## ▶️ How to Run the Project

1. Clone the repository

```bash
git clone https://github.com/manogna006/Data-cleaning-visualisation.git
```

2. Navigate to the project folder

```bash
cd Data-cleaning-visualisation
```

3. Install the required libraries

```bash
pip install -r requirements.txt
```

4. Run the project

```bash
python data_cleaning.py
```

---

## 📈 Project Outputs

- Cleaned Titanic dataset (`cleaned_titanic.csv`)
- Five data visualization charts
- Improved data quality after preprocessing

---

## 💡 Key Insights

- Missing values were successfully handled.
- Duplicate records were removed.
- Outliers in the Fare column were identified and filtered.
- Most passengers belonged to the adult age group.
- Visualizations helped reveal passenger demographics and survival patterns.

---

## 👩‍💻 Author

**Manogna**

---

## 📜 License

This project is created for educational and learning purposes.
