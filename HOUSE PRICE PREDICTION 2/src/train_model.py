import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import pickle
import os

# load dataset
df = pd.read_csv("data/housing_5000.csv")

# encode location
le = LabelEncoder()
df['location'] = le.fit_transform(df['location'])

# features and target
X = df.drop("price", axis=1)
y = df['price']

# split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# train model
model = LinearRegression()
model.fit(X_train, y_train)

# create model folder if not exists
os.makedirs("model", exist_ok=True)

# save model
pickle.dump(model, open("model/house_price_model.pkl", "wb"))

print("Model trained and saved successfully!")