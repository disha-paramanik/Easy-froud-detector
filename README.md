# Easy-fraud-detector
My first ML project: A simple yet effective fraud detection system. It learns patterns from transaction data to predict if a new payment is safe or fraudulent.
# Credit Card Fraud Detection 💳🚨

A beginner-friendly Machine Learning project to detect fraudulent transactions using Python and Decision Tree.

### Tech Stack
- **Language:** Python 3
- **Libraries:** Pandas, Scikit-Learn
- **Algorithm:** Decision Tree Classifier

### How It Works
The model learns a simple rule from data: `If Amount is high AND Location = Foreign, then Fraud`. It uses `train_test_split` for training and `model.predict()` for live checks.

### How to Run
```bash
pip install pandas scikit-learn
python fraud_check.py
```

### Output
```
=== Easy Fraud Detection Project ===
Amader Data:
   Amount  Location_Flag  Is_Fraud
0      50              0         0
1   10000              1         1
... 
Data theke bojha jacche: Besi amount + Bidesh theke holei Fraud

Model sekhano complete ✅
Model er Accuracy: 100.0 %

--- Live Transaction Check ---
₹100, India:  Safe ✅
₹12000, Bidesh:  Fraud 🚨
```

### Author
Disha Paramanik
