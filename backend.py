import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import string, math
from collections import Counter
import random

# Load dataset
df = pd.read_csv("passwords.csv")

# Feature extraction
def shannon_entropy(s):
    if not s: return 0
    freqs = Counter(s)
    l = len(s)
    return -sum((f/l)*math.log2(f/l) for f in freqs.values())

def extract_features(pw):
    length = len(pw)
    upper = sum(1 for c in pw if c.isupper())
    lower = sum(1 for c in pw if c.islower())
    digits = sum(1 for c in pw if c.isdigit())
    symbols = sum(1 for c in pw if c in string.punctuation)
    unique = len(set(pw))
    entropy = shannon_entropy(pw)
    return [length, upper, lower, digits, symbols, unique, entropy]

X = [extract_features(p) for p in df["password"]]
y = df["strength"].map({"Weak":0,"Medium":1,"Strong":2})

# Train model
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
model = DecisionTreeClassifier()
model.fit(X_train, y_train)
print("Accuracy:", accuracy_score(y_test, model.predict(X_test)))

# Predict new password
pw = input("Enter a password: ")
pred = model.predict([extract_features(pw)])[0]
labels = ["Weak", "Medium", "Strong"]
print("Predicted Strength:", labels[pred])

# Suggest stronger passwords
def make_stronger(pw):
    s1 = pw + random.choice(["!", "@", "#"]) + str(random.randint(10,99))
    s2 = ''.join(random.choice([c.upper(), c.lower()]) for c in pw) + str(random.randint(100,999))
    return [s1, s2]

if pred != 2:
    print("Try these stronger passwords:")
    for s in make_stronger(pw):
        print("-", s)
