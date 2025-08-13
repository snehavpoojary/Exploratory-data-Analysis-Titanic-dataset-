 Titanic Exploratory Data Analysis (EDA)

This project performs an **Exploratory Data Analysis** on the famous Titanic dataset, exploring factors that influenced passenger survival.  
The goal is to clean the dataset, analyze trends, and visualize correlations using Python.

---

 Dataset
The dataset contains information about passengers aboard the Titanic, including:
- **Numerical features:** Age, Fare, SibSp (siblings/spouses aboard), Parch (parents/children aboard), etc.
- **Categorical features:** Name, Sex, Ticket, Cabin, Embarked, Passenger Class.

Dataset used: **titanic_cleaned.csv** (preprocessed version of the Kaggle Titanic dataset).

---

 EDA Steps
1. **Data Cleaning**  
   - Handling missing values (Age, Embarked, Cabin)
   - Removing duplicates
   - Encoding categorical variables (`Sex`, `Embarked`)

2. **Data Visualization**  
   - Distribution of passenger ages  
   - Survival rate by gender  
   - Survival rate by passenger class  
   - Correlation heatmap with encoded features

3. **Feature Engineering**  
   - Conversion of categorical variables into numeric form
   - Extraction of new features (if required)

---

 Key Insights
- **Women had a much higher survival rate** compared to men.
- **First-class passengers survived more often** than second and third class.
- Younger passengers tended to survive more.
- Fare showed a slight positive correlation with survival.

---



 Technologies Used
- **Python 3**
- **Pandas** for data manipulation
- **Matplotlib & Seaborn** for visualization
- **NumPy** for numerical computations

---

 How to Run the Project
1. Clone the repository:
   ```bash
   git clone https://github.com/YourUsername/titanic-eda.git
   cd titanic-eda
