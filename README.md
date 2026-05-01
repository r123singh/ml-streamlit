# 📊 ML Streamlit Apps

A collection of interactive machine learning demo apps built with [Streamlit](https://streamlit.io/). Each app showcases a different machine learning project, allowing you to experiment with datasets and models in your browser with no coding required.

## 🚀 Demos Included

- **🍴 Zomato Analysis** (`zomato_analysis.py`): Explore and visualize restaurant data from Zomato, including cuisine trends, price distribution, ratings, and more.
- **🏠 House Price Prediction** (`house_predictor.py`): Predict housing prices based on input features such as area, location, and number of bedrooms.
- **🎥 Movie Revenue Prediction** (`movie_revenue_predictor.py`): Estimate the box office revenue of a movie given genre, director, and budget.
- **🌸 Iris Flower Classifier** (`iris_flower_classifier.py`): Classic classification demo — identify the species of iris flower from petal/sepal measurements.

## 🖥️ Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/your_username/ml-streamlit.git
cd ml-streamlit
```

### 2. Install dependencies

Using pip:  
```bash
pip install -r requirements.txt
```

### 3. Run the app

```bash
streamlit run app.py
```

This will launch a sidebar navigation for accessing each project page.

## 📁 Project Structure

```
ml-streamlit/
├── app.py                     # Main navigation app
├── zomato_analysis.py         # Zomato Data Analysis app
├── house_predictor.py         # House Price Prediction app
├── movie_revenue_predictor.py # Movie Revenue Prediction app
├── iris_flower_classifier.py  # Iris Flower Classifier app
├── IMDB-Movie-Data.csv        # Sample data for Movie Revenue Prediction
├── requirements.txt           # Python dependencies
└── README.md
```

## ⚡ Features

- **One-click deploy:** All apps run locally or on Streamlit Cloud.
- **Interactive UI:** Customize inputs, explore visuals, and see predictions instantly.
- **Modular:** Easily add your own `.py` file for new projects.

## 📦 Dependencies

- Python 3.7+
- streamlit
- pandas, numpy, matplotlib, seaborn
- scikit-learn

Install all dependencies with:
```bash
pip install -r requirements.txt
```

## 📷 Screenshots

![App Navigation](https://github.com/r123singh/ml-streamlit/raw/main/assets/screenshots/main.png)
![Movie Revenue Prediction Demo](https://github.com/r123singh/ml-streamlit/raw/main/assets/screenshots/movie_prediction.png)

*Replace above with your own screenshots if available.*

## 🤝 Contributing

Contributions welcome! You can add new ML demo apps or improve the UI.

## 📝 License

MIT License

---

Created by [Your Name]  
Built with [Streamlit](https://streamlit.io/)