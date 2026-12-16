# California House Price Prediction

## Project Overview

This project uses Machine Learning to predict median house values in California using the California Housing Dataset.

The project applies a **Linear Regression** algorithm to learn the relationship between housing features and median house values. It also includes an interactive web application built with **Streamlit**, allowing users to enter housing information and receive predicted values.

## Objectives

- Explore and understand the California Housing Dataset.
- Perform Exploratory Data Analysis (EDA).
- Identify relationships between housing features and house prices.
- Prepare and preprocess the dataset for Machine Learning.
- Train a Linear Regression model.
- Evaluate the model's performance.
- Develop an interactive house price prediction application using Streamlit.

## Dataset

The project uses the California Housing Dataset available through Scikit-learn.

**Dataset information:**
- Number of records: 20,640
- Number of input features: 8
- Target variable: Median house value

### Features

| Feature | Description |
|---|---|
| MedInc | Median income in the area |
| HouseAge | Median house age |
| AveRooms | Average number of rooms |
| AveBedrms | Average number of bedrooms |
| Population | Population of the area |
| AveOccup | Average household occupancy |
| Latitude | Geographic latitude |
| Longitude | Geographic longitude |
| Price | Median house value (target) |

**Note:** The target variable is measured in units of $100,000. The dataset represents census block groups, not individual houses. Its target values are capped at $500,000.

## Technologies Used

- Python
- Jupyter Notebook
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib

## Project Workflow

The project follows these steps:

1. Import the required Python libraries.
2. Load the California Housing Dataset.
3. Perform Exploratory Data Analysis.
4. Check for missing values and duplicates.
5. Visualize feature distributions and correlations.
6. Select input features and target variable.
7. Split the dataset into training and testing sets.
8. Standardize the input features.
9. Train a Linear Regression model.
10. Generate house value predictions.
11. Evaluate model performance.
12. Save the trained model and scaler.
13. Build an interactive Streamlit application.
14. Test the application with different inputs.

## Model Development

The dataset was divided into training and testing sets:

- Training data: 80%
- Testing data: 20%

The `StandardScaler` preprocessing technique was used to standardize the input features.

A Linear Regression model was trained using the training dataset and evaluated using the testing dataset.

## Model Evaluation

The model was evaluated using:

- **Mean Absolute Error (MAE):** Measures the average absolute difference between actual and predicted values.
- **R-squared (R²):** Measures how much of the variation in the target variable is explained by the model.

### Results

| Evaluation Metric | Result |
|---|---:|
| Mean Absolute Error (MAE) | $53,320 |
| R-squared (R²) | 0.57 |

### Interpretation

- The model has an MAE of approximately $53,320, meaning its predictions differ from actual median values by about $53,320 on average.
- The R² score of 0.57 means the model explains approximately 57% of the variation in median house values.

These results provide a baseline for further model improvement.

## Project Structure

```text
House Price Prediction Project/
│
├── house_price_prediction.ipynb
├── streamlit_app.py
├── house_price_model.pkl
├── house_price_scaler.pkl
├── README.md
│
└── requirements.txt
```



## Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
```

Move into the project directory:

```bash
cd "House Price Prediction Project"
```

### 2. Install Required Libraries

```bash
pip install pandas numpy matplotlib seaborn scikit-learn streamlit joblib jupyter
```

Alternatively, install dependencies from the requirements file:

```bash
pip install -r requirements.txt
```

### 3. Run the Jupyter Notebook

```bash
jupyter notebook
```

Open the project notebook and run the cells to explore the dataset, train the model, and evaluate its performance.

### 4. Run the Streamlit Application

Ensure the following files are in the same project directory:

- `streamlit_app.py`
- `house_price_model.pkl`
- `house_price_scaler.pkl`

Run:

```bash
python -m streamlit run streamlit_app.py
```

Open the local URL displayed in your terminal, usually:

```text
http://localhost:8501
```

## Using the Application

1. Open the Streamlit application in your browser.
2. Enter the required housing information.
3. Click the **Predict House Price** button.
4. View the estimated median house value.

The application uses the saved scaler to preprocess the input before passing it to the trained Linear Regression model.

## Limitations

- The model uses a relatively simple Linear Regression algorithm.
- The R² score indicates that some variation in house values is not explained by the model.
- Predictions are based on historical census block-group data.
- The dataset's target values are capped at $500,000.
- Predictions should not be treated as professional property valuations or guaranteed market prices.

## Future Improvements

The project can be improved by:

- Trying more advanced algorithms such as Random Forest and Gradient Boosting.
- Performing hyperparameter tuning.
- Applying cross-validation.
- Improving feature engineering.
- Comparing multiple regression models.
- Enhancing the Streamlit application's user interface.
- Evaluating additional performance metrics.

## Conclusion

This project demonstrates how Machine Learning can be applied to a regression problem using real-world housing data.

Through data exploration, preprocessing, model training, evaluation, and application development, the project provides practical experience in building an end-to-end Machine Learning solution.

The Streamlit application makes the trained model accessible through a simple interactive interface.

## Frances Chukwuocha

**Name:** [Frances Chukwuocha]

**Project:** California House Price Prediction

**Field:** Data Science / Machine Learning

---

*This project was developed for educational and learning purposes.*