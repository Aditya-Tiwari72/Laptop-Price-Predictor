# 💻 Laptop Price Predictor

A Machine Learning web application that predicts the estimated market price of a laptop based on its specifications like Brand, RAM, Processor, GPU, and Display details. 

**🔗 Live Demo:** [Click here to view the live project](https://laptop-price-predictor-n4gi.onrender.com/)

## 🚀 Features
* **Accurate Predictions:** Uses a Machine Learning model trained on 2022 laptop market datasets.
* **Interactive UI:** Clean and easy-to-use web interface built with HTML/CSS.
* **Multiple Parameters:** Takes into account various features like Touchscreen, IPS Panel, Memory Type (SSD/HDD), and Screen Resolution to calculate the price.

## 🛠️ Tech Stack
* **Language:** Python
* **Machine Learning:** Scikit-Learn, Pandas, NumPy
* **Web Framework:** Flask
* **Frontend:** HTML, CSS
* **Deployment:** Render 

## 📂 Dataset Used
The model is trained on the year 2022 laptop market dataset. You can view the dataset used for training here: [laptop_data.csv](https://github.com/Aditya-Tiwari72/Laptop-Price-Predictor/blob/a3ba5df12cf1eaaec47e63f3bf32b792536ba7ca/laptop_data.csv)

## 💻 How to Run Locally

If you want to run this project on your own machine, follow these steps:

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Aditya-Tiwari72/Laptop-Price-Predictor.git
   ```

2. **Navigate to the project directory:**
   ```bash
   cd Laptop-Price-Predictor
   ```

3. **Create a virtual environment (Recommended):**
   ```bash
   python -m venv venv
   # On Windows use:
   venv\Scripts\activate
   # On Mac/Linux use:
   source venv/bin/activate
   ```

4. **Install the required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the application:**
   ```bash
   python app.py
   ```

6. **Open your browser:**
   Go to `http://127.0.0.1:5000/` to view the app locally.
   
