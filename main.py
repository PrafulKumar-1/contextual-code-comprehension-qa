import nltk
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Download necessary NLTK data (only needs to be done once)
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

def preprocess_text(text):
    """
    Preprocesses the input text by removing special characters,
    converting to lowercase, and removing stop words.
    """
    text = re.sub(r'[^\w\s]', '', text)
    text = text.lower()
    stop_words = set(stopwords.words('english'))
    word_tokens = word_tokenize(text)
    filtered_text = [w for w in word_tokens if not w in stop_words]
    return " ".join(filtered_text)

def create_context_from_code(code_snippet):
    """
    Extracts context from code comments and structure.
    This is a simplified example and can be expanded.
    """
    lines = code_snippet.split('\n')
    context = []
    for line in lines:
        line = line.strip()
        if line.startswith('#'):  # Extract comments
            context.append(line[1:].strip())
        elif line.startswith('def') or line.startswith('class'): # Extract function/class definitions
            context.append(line)
    return " ".join(context)

def answer_question(question, context):
    """
    Answers a question based on the given context using TF-IDF and cosine similarity.
    """
    preprocessed_question = preprocess_text(question)
    preprocessed_context = preprocess_text(context)

    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform([preprocessed_question, preprocessed_context])

    similarity_score = cosine_similarity(vectors[0], vectors[1])[0][0]

    if similarity_score > 0.1: # Threshold for relevance
        return "Answer: " + context # Return the entire context as the answer (simplification)
    else:
        return "Answer: I'm sorry, I don't have enough information to answer that question."

# Example Usage:
code_snippet = """
# This function calculates the sum of two numbers.
def add(x, y):
    # It takes two arguments, x and y.
    return x + y

# This is a class for a simple calculator.
class Calculator:
    # It has an add method.
    def __init__(self):
        pass

    def subtract(self, x, y):
        return x - y
"""

context = create_context_from_code(code_snippet)

question1 = "What does the add function do?"
answer1 = answer_question(question1, context)
print(f"Question: {question1}")
print(answer1)

question2 = "What is the purpose of the Calculator class?"
answer2 = answer_question(question2, context)
print(f"\nQuestion: {question2}")
print(answer2)

question3 = "How do I multiply two numbers?" # Irrelevant question
answer3 = answer_question(question3, context)
print(f"\nQuestion: {question3}")
print(answer3)