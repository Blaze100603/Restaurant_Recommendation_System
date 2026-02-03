
## 1. Project Overview

The goal of this project is to design and deploy a **restaurant recommendation system** that suggests relevant restaurants to users based on preferences such as **city, cuisine, rating, and cost**. The system uses **machine learning–based similarity or clustering techniques** and is deployed as an **interactive Streamlit web application**.

The solution follows a **data-driven recommendation pipeline**, ensuring clean preprocessing, robust feature encoding, accurate recommendation logic, and a user-friendly interface.

---

## 2. Dataset Description

**Input Dataset (CSV):**

| Column Name  | Type        | Description          |
| ------------ | ----------- | -------------------- |
| id           | Numerical   | Unique restaurant ID |
| name         | Categorical | Restaurant name      |
| city         | Categorical | Location city        |
| rating       | Numerical   | Average user rating  |
| rating_count | Numerical   | Number of ratings    |
| cost         | Numerical   | Average cost for two |
| cuisine      | Categorical | Cuisine types        |
| lic_no       | Categorical | License number       |
| link         | Categorical | Restaurant URL       |
| address      | Categorical | Physical address     |
| menu         | Categorical | Menu details         |

**Features used for recommendations:**

* `city`
* `cuisine`
* `rating`
* `cost`
* `rating_count` (optional weight)

---

## 3. Data Understanding and Cleaning

### 3.1 Duplicate Removal

* Identify duplicate rows using full-row comparison or restaurant name + city.
* Retain the most recent or most complete record.
* Remove redundant entries to avoid biased recommendations.

### 3.2 Missing Value Handling

* **Categorical Columns:**

  * Replace missing values with `"Unknown"` or drop if sparsity is high.
* **Numerical Columns:**

  * `rating`: impute with median or drop rows with no rating.
  * `cost`: impute using city-level median cost.
* Columns irrelevant to recommendations (e.g., `menu`, `link`) may be retained only for display.

### 3.3 Output

* Save the cleaned dataset as:

```
cleaned_data.csv
```

---

## 4. Data Preprocessing

### 4.1 Feature Selection

* Retain only **relevant columns** for modeling:

```
city, cuisine, rating, rating_count, cost
```

### 4.2 One-Hot Encoding

* Apply **One-Hot Encoding** to:

  * `city`
  * `cuisine`
* Use `sklearn.preprocessing.OneHotEncoder` with:

  * `handle_unknown='ignore'`
  * `sparse=False`

### 4.3 Feature Scaling (Recommended)

* Apply **StandardScaler** or **MinMaxScaler** on numerical features:

  * `rating`
  * `cost`
  * `rating_count`

### 4.4 Index Consistency

* Ensure:

```
cleaned_data.csv.index == encoded_data.csv.index
```

This guarantees accurate mapping from model output back to human-readable data.

### 4.5 Output Artifacts

* Encoded dataset:

```
encoded_data.csv
```

* Serialized encoder:

```
encoder.pkl
```

---

## 5. Recommendation Methodology

### 5.1 Approach Options

#### Option A: Cosine Similarity (Recommended)

* Treat each restaurant as a **feature vector**.
* Compute **cosine similarity** between user input vector and restaurant vectors.
* Advantages:

  * No need to predefine clusters
  * More flexible and personalized
  * Better suited for recommendation systems

#### Option B: K-Means Clustering

* Cluster restaurants based on encoded features.
* Identify nearest cluster for user input.
* Recommend top-N restaurants within that cluster.

---

### 5.2 Recommendation Flow (Cosine Similarity)

1. Convert user inputs into a feature vector using `encoder.pkl`
2. Scale numerical inputs
3. Compute cosine similarity against `encoded_data.csv`
4. Rank restaurants by similarity score
5. Select top-N recommendations
6. Map indices back to `cleaned_data.csv`

---

## 6. Streamlit Application Design

### 6.1 Application Architecture

```
streamlit_app.py
│
├── Load cleaned_data.csv
├── Load encoded_data.csv
├── Load encoder.pkl
├── Accept user inputs
├── Transform inputs
├── Run recommendation logic
└── Display results
```

---

### 6.2 User Input Components

* City (Dropdown)
* Cuisine (Multi-select)
* Minimum Rating (Slider)
* Cost Range (Slider)
* Number of Recommendations (Slider)

---

### 6.3 Recommendation Engine

* Dynamically generates recommendations based on user input
* Filters low-quality results (e.g., rating < threshold)
* Handles unseen cities/cuisines gracefully

---

### 6.4 Output Display

For each recommended restaurant:

* Name
* City
* Cuisine
* Rating
* Cost
* Address

Displayed using:

* Tables
* Expandable cards
* Ranking order

---

## 7. Results and Deliverables

### 7.1 Data Artifacts

* `cleaned_data.csv` – Clean, readable dataset
* `encoded_data.csv` – Model-ready numerical dataset
* `encoder.pkl` – Serialized encoder for deployment

### 7.2 Functional System

* Fully working recommendation engine
* Real-time predictions via Streamlit

### 7.3 User Interface

* Intuitive and responsive design
* Clear recommendation output
* Error-free interaction

---

## 8. Evaluation Metrics

### 8.1 Recommendation Quality

* Relevance to user preferences
* Diversity of recommendations
* Manual inspection and user testing

### 8.2 Application Usability

* Ease of navigation
* Input clarity
* Response time

### 8.3 Data Alignment

* Index consistency between datasets
* Correct mapping of results

---

## 9. Timeline (7-Day Plan)

| Day   | Task                               |
| ----- | ---------------------------------- |
| Day 1 | Data understanding and exploration |
| Day 2 | Data cleaning and preprocessing    |
| Day 3 | Feature encoding and scaling       |
| Day 4 | Recommendation engine development  |
| Day 5 | Streamlit UI design                |
| Day 6 | Integration and testing            |
| Day 7 | Documentation and final review     |

---

## 10. Business Impact

* **Personalized Discovery:** Enhances customer satisfaction
* **Data-Driven Insights:** Identifies popular cuisines and pricing trends
* **Operational Optimization:** Helps restaurants adjust offerings
* **Scalable Design:** Easily extendable to collaborative filtering or deep learning

---

## 11. Future Enhancements

* User-based collaborative filtering
* NLP-based cuisine extraction
* Geolocation-based recommendations
* Hybrid recommender system
* Deployment on cloud platforms

---

### Conclusion

This project demonstrates a **complete recommendation system lifecycle**, from raw data to a deployed application. It integrates **data preprocessing, machine learning, and UI development**, making it a strong portfolio-ready project for **data analytics and recommendation systems**.
