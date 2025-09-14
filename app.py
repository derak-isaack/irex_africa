import re
from flask import Flask, render_template, request
from flask_bootstrap import Bootstrap

app = Flask(__name__)
bootstrap = Bootstrap(app)

# Load word lists
def load_words(filename):
    with open(filename, 'r') as f:
        return set(word.strip().lower() for word in f.readlines())

harmful_words = load_words('harmful_words.txt')
non_harmful_words = load_words('non_harmful.txt')

def classify_text(text):
    text_lower = text.lower()
    words = re.findall(r'\b\w+\b', text_lower)

    # Count harmful and non-harmful words
    harmful_count = sum(1 for word in words if word in harmful_words)
    non_harmful_count = sum(1 for word in words if word in non_harmful_words)

    # Context analysis - check for negation patterns
    negation_words = ['not', 'no', 'never', 'dont', 'doesnt', 'didnt', 'wont', 'wouldnt', 'cant', 'cannot']
    negation_context = any(neg in text_lower for neg in negation_words)

    # Calculate confidence scores
    total_words = len(words)
    if total_words == 0:
        return "Neutral", 0.0, 0.0, "No words found in text"

    harmful_score = (harmful_count / total_words) * 100
    non_harmful_score = (non_harmful_count / total_words) * 100

    # Adjust scores based on context
    if negation_context and harmful_count > 0:
        harmful_score *= 0.5  # Reduce harmful score if negation is present

    # Determine classification
    if harmful_score > non_harmful_score and harmful_score > 10:
        classification = "Harmful/Cyberbullying"
        confidence = min(harmful_score, 100)
    elif non_harmful_score > harmful_score and non_harmful_score > 10:
        classification = "Non-Harmful"
        confidence = min(non_harmful_score, 100)
    else:
        classification = "Neutral"
        confidence = max(100 - (harmful_score + non_harmful_score), 0)

    # Generate explanation
    explanation = f"Found {harmful_count} harmful words and {non_harmful_count} non-harmful words out of {total_words} total words."
    if negation_context:
        explanation += " Negation detected - this may reduce the harmful intent."

    return classification, confidence, harmful_score, explanation

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    if request.method == 'POST':
        text = request.form.get('text', '')
        if text.strip():
            classification, confidence, harmful_score, explanation = classify_text(text)
            result = {
                'text': text,
                'classification': classification,
                'confidence': round(confidence, 2),
                'harmful_score': round(harmful_score, 2),
                'explanation': explanation
            }
    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)
