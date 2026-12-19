# 🍽️ FoodWise – Smart Canteen Food Waste Prediction System

**Predict Smart. Cook Right. Waste Less.**

FoodWise is a machine learning-based food demand prediction and adaptive decision-support system designed for Shoba Canteen at Hindusthan College of Engineering and Technology (HICET), Coimbatore.

The system analyzes historical food sales patterns, predicts future demand, recommends food preparation quantities and handles unexpected real-world situations to minimize food wastage.

## 📌 Problem Statement

**The Food That Nobody Wants to Waste**

A college canteen prepares food daily, but customer demand is unpredictable. Overproduction leads to food wastage and financial losses, while underproduction results in food shortages and customer dissatisfaction.

The challenge is to develop a prediction or decision-support system using simulated historical data that can minimize food wastage and adapt to sudden changes in demand.

## 💡 Proposed Solution

FoodWise combines Random Forest Regression with rule-based decision-making to provide intelligent food preparation recommendations.

The system helps canteen managers:

- Predict daily food demand.
- Determine appropriate food preparation quantities.
- Respond to sudden changes in demand.
- Identify potential food surplus.
- Manage limited ingredient availability.
- Analyze historical sales and food wastage.
- Make informed and sustainable decisions.

## 🚀 Key Features

- **Food Demand Prediction:** Predicts food demand based on historical sales, food items and days of the week.
- **Interactive Dashboard:** Displays food preparation, sales and wastage statistics.
- **Adaptive Decision Support:** Revises preparation recommendations based on unexpected situations.
- **Historical Data Analysis:** Provides filterable records and downloadable CSV reports.
- **Model Performance Evaluation:** Displays MAE and R² metrics.
- **Unexpected Twist Simulator:** Supports five real-world challenges through interactive inputs.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Pandas | Data preprocessing and analysis |
| NumPy | Numerical calculations |
| Scikit-learn | Machine learning implementation |
| Random Forest Regressor | Food demand prediction |
| Streamlit | Interactive web application |
| CSV | Historical data storage |
| Google Colab | Model training and testing |
| GitHub | Source code management |
| Streamlit Community Cloud | Deployment platform |

## 🧠 Machine Learning Algorithm

FoodWise uses **Random Forest Regression**, a supervised machine learning algorithm that combines multiple decision trees to generate predictions.

Each decision tree produces an individual prediction, and the average of these predictions is used as the final output.

### Model Configuration

| Parameter | Value |
|---|---|
| Algorithm | Random Forest Regressor |
| Number of decision trees | 100 |
| Maximum tree depth | 5 |
| Random state | 42 |
| Training split | 80% |
| Testing split | 20% |

### Input Features

- Day of the week
- Food item

### Target Variable

- Number of food portions sold

## 📊 Dataset

The project uses simulated historical data representing food sales at HICET Shoba Canteen.

- Simulation period: 30 calendar days
- Total records: 75
- Training records: 60
- Testing records: 15
- Food items: Idli, Fried Rice and Samosa

### Dataset Attributes

| Attribute | Description |
|---|---|
| Date | Date of food preparation |
| Day | Day of the week |
| Food | Name of the food item |
| Prepared | Number of portions prepared |
| Sold | Number of portions sold |
| Wasted | Number of unsold portions |

Food wastage is calculated as:

**Food Wasted = Food Prepared − Food Sold**

## 📈 Model Performance

The Random Forest model was trained and evaluated successfully using Google Colab.

| Evaluation Metric | Result |
|---|---:|
| R² Score | 0.9596 |
| Mean Absolute Error | 6.69 portions |
| Training records | 60 |
| Testing records | 15 |

The model explains approximately 95.96% of the variation in sales within the simulated test dataset, with an average absolute prediction error of 6.69 portions.

### Sample Predictions

| Day | Food Item | Predicted Demand |
|---|---|---:|
| Monday | Idli | 180 |
| Monday | Fried Rice | 130 |
| Saturday | Fried Rice | 73 |

## ⚡ Unexpected Real-World Challenges

FoodWise includes an adaptive decision-support module to handle five unexpected situations.

### 13.1 – Demand Reverses

Handles sudden demand reductions after food has already been prepared.

- Calculates committed food stock.
- Identifies projected surplus.
- Revises future production quantities.
- Prevents unnecessary additional cooking.

### 13.2 – Forecast Confidence Disappears

Handles missing historical records.

- Allows users to remove selected historical dates.
- Retrains the prediction model.
- Compares complete-data and reduced-data forecasts.
- Provides a heuristic demand range and conservative preparation plan.

### 13.3 – Competing Menu Choices

Handles situations where a preferred food item becomes unavailable.

- Accepts different customer substitution percentages.
- Calculates revised alternative dish demand.
- Identifies unmet customer demand.

### 13.4 – Budget Restriction

Handles limited ingredient availability.

- Allocates available ingredients based on forecast uncertainty.
- Prioritizes more reliable demand forecasts.
- Displays planned portions, remaining ingredients and unmet demand.

### 13.5 – Sales Are Not True Demand

Handles situations where food items sell out early.

- Allows users to mark stockout dates.
- Excludes stockout observations from ordinary demand training.
- Compares predictions with and without stockout flags.
- Displays estimated uncertainty ranges.

## ⚙️ System Architecture

Historical Simulated Data

↓

Data Preprocessing

↓

Random Forest Regression

↓

Food Demand Prediction

↓

Adaptive Decision-Support Engine

↓

Streamlit Dashboard

↓

Food Preparation Recommendations

## 📂 Project Structure

| File | Description |
|---|---|
| `generate_data.py` | Generates simulated historical canteen data |
| `canteen_data.csv` | Stores historical food sales records |
| `model.py` | Trains and evaluates the Random Forest model |
| `app.py` | Main Streamlit web application |
| `twists.py` | Handles five unexpected real-world challenges |
| `requirements.txt` | Contains required Python libraries |
| `README.md` | Project documentation |

## 💻 Installation and Setup

### Step 1: Clone the Repository

Clone this repository using its GitHub URL and navigate to the FoodWise directory.

### Step 2: Install Dependencies

    pip install -r requirements.txt

### Step 3: Generate the Dataset

    python generate_data.py

### Step 4: Train the Machine Learning Model

    python model.py

### Step 5: Run the Application

    python -m streamlit run app.py

Open the application in your browser:

http://localhost:8501

## 🌐 Deployment

The application can be deployed using Streamlit Community Cloud by connecting the GitHub repository and selecting `app.py` as the main application file.

## 🌱 Sustainable Development Goals

FoodWise aligns with the following United Nations Sustainable Development Goals:

- **SDG 2 – Zero Hunger**
- **SDG 12 – Responsible Consumption and Production**
- **SDG 13 – Climate Action**

The project encourages responsible food preparation, efficient resource utilization and reduced food wastage.

## ⚠️ Limitations

- The current dataset is simulated and does not represent verified canteen sales.
- Prediction performance may differ when applied to real-world data.
- Uncertainty ranges are heuristic estimates rather than statistically calibrated confidence intervals.
- Ingredient allocation assumes one ingredient unit per portion.
- Stockout observations are simulated, and actual unmet demand remains unknown.
- Surplus food must be managed according to appropriate food safety requirements.

## 🔮 Future Enhancements

- Integration with real-time canteen sales records.
- Student attendance-based demand prediction.
- Digital inventory management.
- Student food pre-ordering system.
- Automated demand change notifications.
- Advanced forecasting and ingredient optimization.
- Multi-canteen support.

## 🏫 Project Information

**Project Name:** FoodWise

**Institution:** Hindusthan College of Engineering and Technology, Coimbatore

**Use Case:** Shoba Canteen

**Domain:** Machine Learning, Data Analytics and Sustainability

**Category:** Unexpected Real-World Situations

**Problem Statement:** Problem 13 – The Food That Nobody Wants to Waste

## 🤝 Contributions

Contributions, suggestions and improvements are welcome.

## ⭐ Conclusion

FoodWise demonstrates how machine learning and adaptive decision-making can help college canteens make better food preparation decisions, reduce unnecessary wastage and improve resource utilization.

The system goes beyond demand prediction by helping canteen managers respond effectively to unexpected real-world situations.

---

**FoodWise – Every Portion Matters.**
