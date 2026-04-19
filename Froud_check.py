
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

print("=== Easy Fraud Detection Project ===") 
data = {
    'Amount': [50, 10000, 200, 80, 15000, 120, 90, 8000, 300, 70],
    'Location_Flag': [0, 1, 0, 0, 1, 0, 0, 1, 0, 0], 
    'Is_Fraud': [0, 1, 0, 0, 1, 0, 0, 1, 0, 0] 
}
df = pd.DataFrame(data)

print("Amader Data:")
print(df)
print("\nData theke bojha jacche: Besi amount + Bidesh theke holei Fraud")

X = df[['Amount', 'Location_Flag']]
y = df['Is_Fraud']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=1)
model = DecisionTreeClassifier()
model.fit(X_train, y_train)
print("\nModel sekhano complete ✅")

prediction = model.predict(X_test)
accuracy = accuracy_score(y_test, prediction)
print("Model er Accuracy:", accuracy * 100, "%")

print("\n--- Live Transaction Check ---")
new_txn1 = [[100, 0]]
result1 = model.predict(new_txn1)
print("₹100, India: ", "Fraud 🚨" if result1[0]==1 else "Safe ✅")

new_txn2 = [[12000, 1]]
result2 = model.predict(new_txn2)
print("₹12000, Bidesh: ", "Fraud 🚨" if result2[0]==1 else "Safe ✅")
