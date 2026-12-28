# 🎓 Student Performance Prediction

### Machine Learning Model Comparison & Interactive Prediction Dashboard

A machine learning project that predicts student exam scores using academic, personal, and educational factors.

The project compares **five regression algorithms**, evaluates their performance using cross-validation, and provides an interactive **Streamlit dashboard** for predicting student marks.

## 🚀 Features

- Predict student exam scores using machine learning.
- Compare five regression algorithms.
- Evaluate models using MAE and R².
- Analyze training and testing performance.
- Visualize model comparison results.
- Generate predictions through an interactive Streamlit application.
- Save and reuse the trained model.

## 📊 Dataset

**Dataset:** Student Performance Factors

| Property | Details |
|---|---|
| Total Records | 6,607 |
| Total Columns | 20 |
| Input Features | 19 |
| Target Variable | `Exam_Score` |
| Training Split | 80% |
| Testing Split | 20% |

### Input Features

The dataset includes:

- Study hours and attendance
- Previous exam scores
- Sleep hours and physical activity
- Tutoring sessions
- Parental involvement and education
- School and teacher quality
- Access to educational resources
- Other academic and personal factors

Missing categorical values were handled during preprocessing.

## 🤖 Machine Learning Models

Five regression algorithms were evaluated:

1. Linear Regression
2. Ridge Regression
3. Polynomial Regression
4. Random Forest Regressor
5. Gradient Boosting Regressor

All models were evaluated using **5-fold cross-validation** on the training data.

### Model Comparison

| Model | CV MAE | CV R² |
|---|---:|---:|
| **Ridge Regression** | **0.5070** | **0.7233** |
| Linear Regression | 0.5070 | 0.7233 |
| Polynomial Regression | 0.7740 | 0.6901 |
| Gradient Boosting | 1.1725 | 0.6307 |
| Random Forest | 1.3162 | 0.5836 |

**Selected Model: Ridge Regression**

Ridge Regression achieved the lowest cross-validation MAE, although its performance was nearly identical to Linear Regression.

This comparison demonstrates that more complex models do not necessarily outperform simpler approaches.

## 📈 Model Performance

The selected Ridge Regression model achieved the following results during the initial evaluation:

| Metric | Result |
|---|---:|
| Training R² | 0.7175 |
| Testing R² | 0.7699 |
| Testing MAE | 0.4499 |
| Testing RMSE | 1.8033 |

The testing R² indicates that the model explained approximately **77% of the variation** in exam scores.

The MAE indicates an average absolute prediction error of approximately **0.45 marks**.

> **Note:** These results are from the initial evaluation. The final deployment pipeline was retrained with integrated preprocessing, so its performance should be verified separately.

## 📉 Model Comparison Visualization

![Model Comparison](results/model_comparison.png)

## 🖥️ Streamlit Dashboard

The application includes two main sections:

### 🎯 Student Marks Prediction

Users can enter student information such as:

- Study hours
- Attendance percentage
- Previous exam scores
- Academic and personal factors

The application processes these inputs and generates an estimated exam score using the trained Ridge Regression model.

### 📊 Model Comparison

The dashboard displays:

- Performance of all five algorithms
- Cross-validation MAE
- Cross-validation R²
- Visual model comparison

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Scikit-learn | Model training and evaluation |
| Matplotlib | Data visualization |
| Streamlit | Interactive web application |
| Joblib | Model serialization |
| Jupyter Notebook | Experimentation and analysis |

## 📁 Project Structure

```text
student-marks-prediction/
│
├── data/
│   └── StudentPerformanceFactors.csv
│
├── notebooks/
│   └── training.ipynb
│
├── models/
│   └── best_model.pkl
│
├── results/
│   ├── model_comparison.csv
│   └── model_comparison.png
│
├── app.py
├── predict.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Anant-083/student-marks-prediction.git
cd student-marks-prediction
```

### 2. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Run the Application

```bash
python -m streamlit run app.py
```

Open the application at:

http://localhost:8501

## 🔍 Methodology

The project follows these steps:

1. Load and explore the student-performance dataset.
2. Identify and handle missing values.
3. Prepare numerical and categorical features.
4. Split the dataset into training and testing sets.
5. Compare five regression algorithms using cross-validation.
6. Select the model with the lowest validation MAE.
7. Evaluate the selected model on the test dataset.
8. Save the trained model and preprocessing pipeline.
9. Integrate the model into a Streamlit application.

## ⚠️ Limitations

- Predictions depend on the quality and representativeness of the dataset.
- The dataset's collection methodology requires further verification.
- Model performance may differ on new student populations.
- Predictions are estimates, not guaranteed academic outcomes.
- The application is intended for educational demonstration, not automated academic decision-making.

## 🔮 Future Improvements

- Validate the model on additional datasets.
- Improve feature engineering and data quality.
- Perform hyperparameter optimization.
- Investigate large prediction errors.
- Add model explainability using SHAP.
- Improve the dashboard with additional visualizations.
- Deploy the application publicly using Streamlit Community Cloud.

## 👨‍💻 Author

**Anant Paul**

GitHub: [Anant-083](https://github.com/Anant-083)

---

⭐ If you find this project useful, consider starring the repository.
