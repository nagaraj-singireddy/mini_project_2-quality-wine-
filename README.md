
# 🍷 WineIQ – Wine Quality Prediction System

### Machine Learning | Python | Flask | HTML | CSS | Scikit-learn

WineIQ is a Machine Learning-based web application designed to predict wine quality using its physicochemical properties.

The application uses a trained K-Nearest Neighbors (KNN) classification model to analyze 11 chemical parameters and generate predictions through a simple, interactive, and user-friendly web interface.

---

## 🚀 Project Overview

Wine quality is influenced by several chemical properties, including acidity, alcohol content, density, and sulphates.

This project integrates Machine Learning with Flask to create a web-based prediction system where users can enter chemical measurements and receive predictions instantly.

## ✨ Key Features

- 🤖 Machine Learning-based wine quality prediction.
- 🧠 K-Nearest Neighbors (KNN) classification algorithm.
- 🌐 Interactive web application using Flask.
- 🎨 Modern and responsive user interface.
- 📊 11 chemical input parameters.
- ⚡ Real-time prediction through user input.
- ✅ Input validation and error handling.
- 📱 Mobile-friendly interface.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| Pandas | Data handling |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning |
| KNN | Classification algorithm |
| HTML5 | Web page structure |
| CSS3 | Interface styling |
| Pickle | Trained model storage |

## 🧪 Input Features

The model accepts the following 11 physicochemical properties:

1. Fixed Acidity
2. Volatile Acidity
3. Citric Acid
4. Residual Sugar
5. Chlorides
6. Free Sulfur Dioxide
7. Total Sulfur Dioxide
8. Density
9. pH
10. Sulphates
11. Alcohol

## 🧠 Machine Learning Model

**Algorithm:** K-Nearest Neighbors (KNN)

The trained classification model is stored as a Pickle file.

The application loads the trained model using Python's Pickle module and uses the input values to generate predictions.

## 📂 Project Structure

```text
WineIQ/
│
├── app.py
├── Mini_project_2.pkl
├── requirements.txt
├── README.md
│
└── templates/
    └── index.html
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/WineIQ.git
```

### 2. Navigate to the Project Folder

```bash
cd WineIQ
```

### 3. Install Required Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Flask Application

```bash
python app.py
```

### 5. Open in Browser

Visit:

```text
http://127.0.0.1:5000
```

## 💻 How to Use

1. Open the WineIQ web application.
2. Enter the 11 wine chemical properties.
3. Click the **Predict Wine Quality** button.
4. The application processes the input using the trained KNN model.
5. View the predicted model class on the result screen.

## 🎯 Project Objective

The primary objective of this project is to demonstrate how Machine Learning classification algorithms can be integrated into a web application to create an interactive prediction system.

It combines data processing, model deployment, backend development, and frontend design into one practical application.

## 🔮 Future Enhancements

- Add prediction history.
- Implement data visualization.
- Display model evaluation metrics.
- Add downloadable prediction reports.
- Deploy the application to a cloud platform.
- Improve the user experience with additional analytics.

## 👨‍💻 Author

**Singireddy Nagaraj**

B.Tech – Computer Science and Engineering


