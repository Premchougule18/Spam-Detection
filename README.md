# 📩 Spam Detection using NLP and Machine Learning

## 📌 Project Overview
This project is an Email/SMS Spam Detection System built using Natural Language Processing (NLP) and Machine Learning. The model classifies text messages as **Spam** or **Ham (Not Spam)** by applying text preprocessing, TF-IDF vectorization, and the Multinomial Naive Bayes algorithm.

The project also includes a Streamlit web application where users can enter a message and instantly receive a spam prediction.

---

## 🚀 Features

- Text preprocessing using NLP
- Stopword removal
- Tokenization
- Stemming
- TF-IDF Vectorization
- Spam/Ham prediction
- Interactive Streamlit Web App
- Clean and user-friendly interface

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- NLTK
- Streamlit
- Pickle

---

## 📂 Project Structure

```
Spam_Detection/
│
├── app.py
├── spam_model.pkl
├── tfidf_vectorizer.pkl
├── spam.csv
├── Spam_Detection.ipynb
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/yourusername/Spam_Detection.git
```

### Navigate to Project

```bash
cd Spam_Detection
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Streamlit App

```bash
streamlit run app.py
```

---

## 📊 Machine Learning Workflow

1. Load Dataset
2. Text Cleaning
3. Tokenization
4. Stopword Removal
5. Stemming
6. TF-IDF Vectorization
7. Train-Test Split
8. Train Multinomial Naive Bayes Model
9. Model Evaluation
10. Save Model using Pickle
11. Deploy with Streamlit

---

## 📈 Model Used

- **Multinomial Naive Bayes**

### NLP Technique

- TF-IDF Vectorizer

---

## 📊 Evaluation Metrics

- Accuracy
- Precision
- Recall
- F1 Score
- Confusion Matrix

---

## 💡 Example Predictions

| Message | Prediction |
|----------|------------|
| Congratulations! You have won a free iPhone. Click here now! | Spam |
| Hey, are we meeting at 7 PM today? | Ham |
| Claim your prize by visiting this website. | Spam |
| Don't forget our meeting tomorrow morning. | Ham |

---

## 🎯 Future Improvements

- Deep Learning (LSTM)
- BERT-based Spam Detection
- Email Spam Classification
- Model Deployment on Cloud
- API Integration

---

## 👨‍💻 Author

**Prem Chougule**

Aspiring AI & Machine Learning Engineer

---

## ⭐ If you like this project, don't forget to give it a Star!
