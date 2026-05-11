#  Email/SMS Spam Classifier

An end-to-end **Machine Learning** project that accurately classifies messages as either 'Spam' or 'Ham' (Not Spam). This tool leverages **Natural Language Processing (NLP)** techniques to clean and analyze text data for high-precision predictions.

##  Project Showcases



## 🚀 Overview
Text data is messy, and this project focuses heavily on the **NLP Pipeline**. The system takes raw text, cleans it, and uses a probabilistic model to determine the likelihood of a message being spam.

### Key Features:
*   **Real-time Prediction:** Enter any message and get an instant result.
*   **NLP Driven:** Uses advanced text cleaning (Stemming, Stopwords removal).
*   **Simple UI:** Developed with **Streamlit** for easy interaction.
*   **High Accuracy:** Trained on the SMS Spam Collection dataset with optimized hyper-parameters.

## Technical Stack
*   **Language:** Python
*   **Framework:** Streamlit
*   **Libraries:** NLTK, Scikit-Learn, Pandas, NumPy
*   **ML Model:** Multinomial Naive Bayes (or your specific model)
*   **Vectorization:** TF-IDF Vectorizer

##  Project Structure
```text

├── app.py                # Streamlit application script
├── model.pkl             # Trained Naive Bayes model
├── vectorizer.pkl        # TF-IDF Vectorizer object
├── Spam_Classifier.ipynb # Data cleaning & Model training notebook
├── requirements.txt      # List of dependencies
└── README.md             # Documentation