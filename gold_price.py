import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score

# Load the dataset
df = pd.read_csv('gld_price_data.csv')
df['Date'] = pd.to_datetime(df['Date'])
correlation_matrix = df.corr()
X = df.drop(['Date', 'GLD'], axis=1)
y = df['GLD']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=2)
model = RandomForestRegressor(n_estimators=300)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

print('R2 Score:', r2_score(y_test, y_pred)) 
y_test=list(y_test)   
plt.plot(y_test, color='blue',label='Actual')
#plt.plot(y_pred, color='green',label='Predicted')
plt.xlabel('Date')
plt.ylabel('GLD Price')
plt.title('Actual vs Predicted GLD Price')
plt.legend()
plt.show()
"""
# Extract date-based features
df['Year'] = df['Date'].dt.year
df['Month'] = df['Date'].dt.month
df['Day'] = df['Date'].dt.day
df['DayOfWeek'] = df['Date'].dt.dayofweek  # Monday=0, Sunday=6
df['Quarter'] = df['Date'].dt.quarter

# Optional: cyclical encoding for Month and Day
df['Month_sin'] = np.sin(2 * np.pi * df['Month'] / 12)
df['Month_cos'] = np.cos(2 * np.pi * df['Month'] / 12)
df['Day_sin'] = np.sin(2 * np.pi * df['Day'] / 31)
df['Day_cos'] = np.cos(2 * np.pi * df['Day'] / 31)

# Select features (keep all numeric columns except original Date and target)
X = df.drop(['Date', 'GLD'], axis=1)
y = df['GLD']

# Split the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=2)

# Train the model
model = RandomForestRegressor(n_estimators=300)
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

print('R2 Score:', r2_score(y_test, y_pred))    
plt.plot(y_test, color='blue',label='Actual')
plt.plot(y_pred, color='green',label='Predicted')
plt.xlabel('Date')
plt.ylabel('GLD Price')
plt.title('Actual vs Predicted GLD Price')
plt.legend()
plt.show()
"""

