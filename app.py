import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from gtts import gTTS
import os

# 1. Dataset chaduvuthunnam
print("Dataset loading...")
try:
    data = pd.read_csv('Crop_recommendation.csv')
except:
    print("First Crop_recommendation.csv file ni folder lo pettu bangaram!")
    exit()

X = data[['N','P','K','temperature','humidity','ph','rainfall']]
y = data['label']

# 2. Model Train chesthunnam
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestClassifier()
model.fit(X_train, y_train)
print("Model Ready! Accuracy:", round(model.score(X_test, y_test)*100, 2), "%")

# 3. Telugu lo matladinche function
def speak_telugu(text):
    print("Assistant:", text)
    tts = gTTS(text=text, lang='te')
    tts.save("output.mp3")
    os.system("start output.mp3")

# 4. Farmer nunchi values aduguthunnam
print("\n--- Raitu Vivaraalu Ivvandi ---")
N = float(input("Nitrogen (N) entha? ex: 90 : "))
P = float(input("Phosphorus (P) entha? ex: 42 : "))
K = float(input("Potassium (K) entha? ex: 43 : "))
temp = float(input("Temperature entha? ex: 25 : "))
humidity = float(input("Humidity entha? ex: 80 : "))
ph = float(input("PH value entha? ex: 6.5 : "))
rainfall = float(input("Rainfall entha? ex: 200 : "))

# 5. Prediction
result = model.predict([[N, P, K, temp, humidity, ph, rainfall]])[0]
print("\nBest Crop:", result)

# 6. Telugu lo cheppadam
telugu_text = f"Mee polam ki {result} pantalu veyadam chala manchidi"
speak_telugu(telugu_text)