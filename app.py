import streamlit as st
import pickle
import string
import nltk

from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer

# -------------------------------
# NLTK Downloads
# -------------------------------
nltk.download('stopwords')

# -------------------------------
# Initialize
# -------------------------------
ps = PorterStemmer()
stop_words = set(stopwords.words('english'))

# -------------------------------
# Text Preprocessing Function
# -------------------------------
def transform_text(text):

    # lowercase
    text = text.lower()

    # tokenize using split instead of nltk.word_tokenize
    text = text.split()

    # remove special characters
    y = []

    for i in text:
        if i.isalnum():
            y.append(i)

    # remove stopwords
    text = y[:]
    y.clear()

    for i in text:
        if i not in stop_words and i not in string.punctuation:
            y.append(i)

    # stemming
    text = y[:]
    y.clear()

    for i in text:
        y.append(ps.stem(i))

    return " ".join(y)

# -------------------------------
# Load Model & Vectorizer
# -------------------------------
tfidf = pickle.load(open('vectorizer.pkl', 'rb'))
model = pickle.load(open('model.pkl', 'rb'))

# -------------------------------
# Streamlit UI
# -------------------------------
st.title("Email / SMS Spam Classifier")

input_sms = st.text_area("Enter your message")

if st.button('Predict'):

    if input_sms.strip() == "":
        st.warning("Please enter a message")

    else:

        # preprocess
        transformed_sms = transform_text(input_sms)

        # vectorize
        vector_input = tfidf.transform([transformed_sms])

        # prediction
        result = model.predict(vector_input)[0]

        # display
        if result == 1:
            st.error("Spam Message")

        else:
            st.success("Not Spam")