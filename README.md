# 🦐 Intelligent Shrimp Feed Optimization System

## Project Overview

This project is a data-driven decision-support system designed to optimize feed usage in shrimp farming. It analyzes shrimp growth conditions and provides **recommended feed quantities**, **growth predictions**, and **performance metrics** to improve yield while reducing cost and environmental impact.

---

##  Objectives

* Optimize feed quantity based on shrimp and environmental conditions
* Improve shrimp growth rate and survival rate
* Reduce overfeeding and farming costs
* Provide explainable recommendations for decision-making

---

## ⚙️ Key Features

### 🔹 1. Feed Optimization Engine

* Rule-based system to recommend feed quantity
* Adjusts based on shrimp weight, temperature, and survival rate

### 🔹 2. Growth Prediction

* Estimates shrimp growth rate based on feed and environmental conditions

### 🔹 3. Performance Metrics

* **Feed Efficiency Index (FEI):** Measures how efficiently feed converts into growth
* **Water Stress Index (WSI):** Evaluates environmental stress impact

### 🔹 4. Explainable Output

* Provides reasons for feed adjustments
* Improves transparency and usability

### 🔹 5. Interactive Web App

* Built using Streamlit
* Users can input real-time values and get instant results

---

## 📊 Input Parameters

* Shrimp Average Weight (grams)
* Water Temperature (°C)
* Survival Rate (%)

---

## Output

* Recommended Feed (grams)
* Predicted Growth Rate (%)
* Feed Efficiency Index (FEI)
* Water Stress Index (WSI)
* Explanation of decision
<img width="1918" height="868" alt="image" src="https://github.com/user-attachments/assets/7979b890-8bb3-42b9-9fc9-a6a146623929" />

---

## How It Works

1. User inputs shrimp farm conditions
2. System calculates base feed using domain rules
3. Adjustments applied based on:

   * Weight
   * Temperature
   * Survival rate
4. Growth is predicted using a simple model
5. Performance metrics (FEI, WSI) are calculated
6. Final recommendation and explanation are displayed

---
## Live Demo
[Click here to use the app] https://shrimp-feed-optimization-5tquxvzuy2vxpezmy57s7t.streamlit.app/

## Tech Stack

* Python
* Pandas
* Streamlit

---

## ▶️ How to Run the Project

### 1. Install dependencies

```bash
pip install streamlit
```

### 2. Run the application

```bash
streamlit run streamlit_app.py
```

### 3. Open in browser

```
http://localhost:8501
```

---

## 📂 Project Structure

```
intelligent_shrimp_feed_opt/
│── streamlit_app.py
│── synthetic_shrimp_farm_analytics_1000.csv
│── feed_optimization.py
│── growth_regression_model.py
│── analysis scripts
│── README.md
```

---

##Key Insights

* Overfeeding reduces survival rate and increases cost
* Optimal temperature range improves shrimp growth
* Feed efficiency helps identify best feeding strategy
* Environmental stress significantly impacts farm performance

---

##Future Improvements

* Integrate real-time IoT sensor data
* Use advanced machine learning models
* Deploy as a cloud-based web application
* Add pond-level performance dashboard

---


##Author

Abi Nantha
