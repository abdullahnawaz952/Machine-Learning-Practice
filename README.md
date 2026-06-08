<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=32&pause=1000&color=00D4FF&center=true&vCenter=true&width=600&lines=ML+Code+Practice+%F0%9F%A4%96;60%2B+Hands-On+Python+Files;From+Basics+to+Deep+Learning" alt="Typing SVG" />

<br/>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white"/>
  <img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white"/>
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white"/>
  <img src="https://img.shields.io/badge/XGBoost-FF6600?style=for-the-badge&logo=xgboost&logoColor=white"/>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Files-60%2B%20Practice%20Scripts-success?style=flat-square"/>
  <img src="https://img.shields.io/badge/Topics-15%2B%20ML%20Concepts-blue?style=flat-square"/>
  <img src="https://img.shields.io/badge/Level-Beginner%20to%20Advanced-orange?style=flat-square"/>
  <img src="https://img.shields.io/badge/Status-Active%20Learning-brightgreen?style=flat-square"/>
</p>

<br/>

> **A complete hands-on Machine Learning practice repository** — covering every major topic from Data Preprocessing to Deep Learning with PyTorch. Each file = one focused concept, coded from scratch.

</div>

---

## 📌 About This Repository

This repository is my personal **Machine Learning practice journal** — 60+ Python files, each dedicated to a specific ML concept. The goal was simple: learn every major ML topic hands-on, without skipping anything.

Every file in this repo represents real practice — not copy-paste tutorials, but actual experimentation: breaking things, fixing them, and understanding *why* they work.

---

## 🗂️ Topics Covered

### 🧹 1. Data Preprocessing
> Cleaning and preparing raw data before feeding it to any model.

| Concept | What's Practiced |
|---|---|
| Missing Value Handling | `fillna`, `ffill`, `bfill`, `dropna`, column-wise fill |
| SimpleImputer | `sklearn` imputer with `mean`, `median`, `most_frequent` strategies |
| Duplicate Removal | `duplicated()`, `drop_duplicates()`, `value_counts()` |
| Type Conversion | `pd.to_numeric()`, `astype()`, `errors='coerce'` |

---

### 🔠 2. Encoding Categorical Data
> Converting text/categorical columns into numbers for ML models.

| Concept | What's Practiced |
|---|---|
| Label Encoding | `LabelEncoder` — fit, transform on string columns |
| Ordinal Encoding | `OrdinalEncoder` — ordered category encoding |
| Manual Mapping | Python `dict` + `.map()` for custom encoding |

---

### 📏 3. Feature Scaling
> Normalizing numerical features so no column dominates the model.

| Concept | What's Practiced |
|---|---|
| StandardScaler | Z-score normalization, before/after distribution plots |
| MinMaxScaler | 0–1 range scaling with visual comparison |
| FunctionTransformer | Log-transform for skewed data using `np.log` |

---

### 📉 4. Outlier Detection & Removal
> Identifying and removing data points that distort model training.

| Concept | What's Practiced |
|---|---|
| IQR Method | Q1, Q3, IQR calculation, fence-based filtering |
| Z-Score Method | Mean ± 3σ boundary, before/after boxplots |
| Skewness Analysis | `df.skew()`, histplot with KDE for distribution check |

---

### 🔍 5. Feature Selection
> Choosing the most relevant features to reduce noise and improve accuracy.

| Concept | What's Practiced |
|---|---|
| Sequential Feature Selector | Forward selection using `mlxtend` with `LogisticRegression` |
| Correlation Heatmap | `sns.heatmap(df.corr())` to detect redundant features |

---

### 📐 6. Dimensionality Reduction
> Compressing high-dimensional data while preserving important patterns.

| Concept | What's Practiced |
|---|---|
| PCA | `PCA(n_components=2)`, explained variance ratio, cumulative variance plot |
| t-SNE | Digit dataset visualization with perplexity tuning |
| UMAP | Fast non-linear dimensionality reduction and comparison with t-SNE |
| PCA + Pipeline | Combining `StandardScaler → PCA → LogisticRegression` in one flow |

---

### 📈 7. Regression
> Predicting continuous numerical values.

| Concept | What's Practiced |
|---|---|
| Simple Linear Regression | Predicting salary from CGPA, train/test split, `score()` |
| Multiple Linear Regression | Multiple features (price prediction dataset) |
| Polynomial Regression | `PolynomialFeatures`, degree tuning |
| Lasso Regression | L1 regularization, `alpha` tuning, coefficient visualization |
| Ridge Regression | L2 regularization, comparison with Lasso |
| Evaluation Metrics | MSE, MAE, RMSE using `sklearn.metrics` |

---

### 🎯 8. Classification
> Predicting which category a data point belongs to.

| Concept | What's Practiced |
|---|---|
| Logistic Regression | Binary classification, OvR multiclass, Iris dataset |
| Naive Bayes | `GaussianNB`, `BernoulliNB`, `MultinomialNB` comparison |
| Decision Tree Classifier | `max_depth` tuning loop, `plot_decision_regions` |
| Support Vector Machine | `SVC(kernel='linear')`, comparison with other classifiers |
| Confusion Matrix | `confusion_matrix`, heatmap visualization |
| Classification Report | Precision, Recall, F1-Score via `classification_report` |
| Class Imbalance | `RandomUnderSampler`, `RandomOverSampler` from `imblearn` |

---

### 🌳 9. Decision Trees
> Tree-based models for both classification and regression tasks.

| Concept | What's Practiced |
|---|---|
| Decision Tree Classifier | Depth loop, overfitting vs underfitting analysis |
| Decision Tree Regressor | `squared_error`, `friedman_mse`, `absolute_error` criteria |
| Hyperparameter Tuning | `GridSearchCV` + `RandomizedSearchCV` with R² scoring |

---

### ✅ 10. Model Validation
> Ensuring the model generalizes well to unseen data.

| Concept | What's Practiced |
|---|---|
| Train-Test Split | `test_size`, `random_state` |
| K-Fold Cross-Validation | `KFold(n_splits=5)`, manual fold loop |
| Leave-One-Out | `LeaveOneOut()` for small datasets |
| LeavePOut | `LeavePOut(p=5)` implementation |
| Stratified K-Fold | `StratifiedKFold` for imbalanced classes |

---

### 🌲 11. Ensemble Methods
> Combining multiple models to achieve better performance.

| Concept | What's Practiced |
|---|---|
| Bagging Classifier / Regressor | `BaggingClassifier`, `BaggingRegressor` |
| Random Forest | `RandomForestClassifier`, `RandomForestRegressor`, feature importances |
| AdaBoost | Weak learner stacking with `AdaBoostClassifier` |
| Gradient Boosting | `GradientBoostingClassifier` with depth & rate tuning |
| Voting Classifier | Hard voting with DT + SVM + GaussianNB |
| Voting Regressor | DT + SVR + LinearRegression combined |
| XGBoost | `XGBRegressor` with early stopping, regularization, feature importance |
| LightGBM | `lgb.train()` with `gbdt` boosting + Optuna hyperparameter optimization |

---

### 🔗 12. Clustering (Unsupervised Learning)
> Grouping data without labels — finding hidden patterns.

| Concept | What's Practiced |
|---|---|
| K-Means Clustering | Elbow method (WCSS plot), `KMeans++`, `n_init` tuning |
| Silhouette Score | Evaluating cluster quality with `silhouette_score` |
| Hierarchical Clustering | Dendrogram using `scipy`, `AgglomerativeClustering` |
| DBSCAN | Density-based clustering on `make_moons` dataset |

---

### 🛒 13. Association Rule Mining
> Discovering item relationships in transactional data.

| Concept | What's Practiced |
|---|---|
| Apriori Algorithm | `mlxtend.frequent_patterns.apriori`, `min_support` |
| FP-Growth Algorithm | `fpgrowth` — faster alternative to Apriori |
| Market Basket Analysis | Grocery transaction dataset, frequency visualization |
| TransactionEncoder | One-hot encoding of itemsets |

---

### ⚙️ 14. ML Pipelines
> Chaining preprocessing and modeling steps into a clean, reproducible workflow.

| Concept | What's Practiced |
|---|---|
| sklearn Pipeline | `StandardScaler → LogisticRegression` in one object |
| Pipeline + PCA | `StandardScaler → PCA → LogisticRegression` |

---

### 🔥 15. Deep Learning with PyTorch
> Neural networks — from tensors to CNNs and LSTMs.

| Concept | What's Practiced |
|---|---|
| Tensors & Autograd | `torch.tensor`, `requires_grad=True`, `.backward()`, gradient computation |
| Feedforward Neural Network | Binary classification (Titanic dataset), `BCELoss`, `Adam` optimizer |
| CNN (Convolutional Neural Network) | MNIST handwritten digit classification, `Conv2d → ReLU → MaxPool → Linear` |
| LSTM (Long Short-Term Memory) | Sequential number prediction, `MinMaxScaler` + `nn.LSTM` |
| Training Loop | `model.train()`, `loss.backward()`, `optimizer.step()`, epoch logging |
| Evaluation | `model.eval()`, `torch.no_grad()`, accuracy calculation |

---

## 🛠️ Tech Stack & Libraries

```
Python 3.8+          → Core language
Pandas               → Data manipulation
NumPy                → Numerical computing
Matplotlib/Seaborn   → Data visualization
Scikit-Learn         → ML algorithms, preprocessing, model selection
imbalanced-learn     → Class imbalance handling
mlxtend              → Feature selection, association rules, decision region plots
XGBoost              → Gradient boosting
LightGBM             → Fast gradient boosting
Optuna               → Hyperparameter optimization
PyTorch              → Deep learning (ANN, CNN, LSTM)
SciPy                → Hierarchical clustering
UMAP-learn           → Non-linear dimensionality reduction
```

---

## 🚀 Getting Started

```bash
# 1. Clone the repository
git clone https://github.com/your-username/ml-code-practice.git
cd ml-code-practice

# 2. Install all dependencies
pip install pandas numpy matplotlib seaborn scikit-learn imbalanced-learn
pip install mlxtend xgboost lightgbm optuna torch torchvision scipy umap-learn

# 3. Run any file
python filename.py
```

> **Note:** Each file is self-contained — it creates or uses its own sample data. No external setup required for most files.

---

## 📁 Repository Structure

```
ml-code-practice/
│
├── 📂 preprocessing/          # Missing values, encoding, scaling, outliers
├── 📂 regression/             # Linear, Polynomial, Lasso, Ridge
├── 📂 classification/         # Logistic, Naive Bayes, SVM, Decision Tree
├── 📂 model_validation/       # KFold, LOO, Stratified splits
├── 📂 ensemble/               # Random Forest, XGBoost, LightGBM, Voting
├── 📂 clustering/             # KMeans, DBSCAN, Hierarchical
├── 📂 association_rules/      # Apriori, FP-Growth
├── 📂 dimensionality/         # PCA, t-SNE, UMAP
├── 📂 pipelines/              # sklearn Pipeline examples
└── 📂 deep_learning/          # PyTorch: ANN, CNN, LSTM
```

---

## 📊 What I Learned

This repository covers the **complete ML workflow**:

```
Raw Data → Cleaning → Encoding → Scaling → Feature Selection
    → Model Training → Validation → Hyperparameter Tuning
        → Ensemble Methods → Deep Learning
```

Every step is practiced with real or realistic datasets — not just toy examples.

---

## 🤝 Contributing

This is a personal learning repository, but suggestions and improvements are always welcome!

1. Fork the repo
2. Create a new branch (`git checkout -b improve-topic`)
3. Commit your changes
4. Open a Pull Request

---

## 📬 Connect

<p align="left">
  <a href="https://github.com/abdullahnawaz952">
    <img src="https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white"/>
  </a>
  <a href="https://github.com/abdullahnawaz952">
    <img src="https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white"/>
  </a>
</p>

---

<div align="center">

**⭐ If this repository helped you learn ML — drop a star! It motivates me to keep going.**

<img src="https://komarev.com/ghpvc/?username=your-username&label=Profile+Views&color=00D4FF&style=flat" alt="profile views" />

</div>
