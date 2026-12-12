# Telugu Agri Voice Assistant

An AI assistant that recommends the best crop based on soil and weather data, and speaks the result in Telugu voice.

## About The Project
Farmers often struggle to decide which crop to grow. This project takes soil nutrients and weather values as input and predicts the best crop using Machine Learning. It then speaks the result in Telugu using voice assistant.

## Dataset
Crop Recommendation Dataset from Kaggle
- Total Rows: 2200
- Total Crops: 22
- Features: N, P, K, Temperature, Humidity, pH, Rainfall

## How To Run
pip install pandas scikit-learn pyttsx3
python app.py

## Example Input
90, 42, 43, 25, 80, 6.5, 200

## Example Output
Best Crop: rice
Voice: "Mee polam ki rice pantalu veyadam chala manchidi"

## Technologies Used
- Python
- Machine Learning - Random Forest Classifier
- pyttsx3 for Voice Output
- GitHub for Version Control
