
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
import joblib

data = pd.read_csv('../dataset/climate_data.csv')

X = data[['temperature', 'humidity', 'pressure']]
y = data['rainfall']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = RandomForestRegressor()
model.fit(X_train, y_train)

joblib.dump(model, 'model.pkl')

print("Model trained and saved successfully.")
