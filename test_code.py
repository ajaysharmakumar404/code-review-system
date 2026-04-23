
# Import necessary libraries

import seaborn as sns
import matplotlib.pyplot as plt
import xarray as xr
import numpy as np
import pandas as pd
from statsmodels.tsa.ar_model import AutoReg
from sklearn.metrics import mean_squared_error
from sklearn.preprocessing import MinMaxScaler
import matplotlib.pyplot as plt

# Step 1: Load SST data
sst_file_path = r"D:\Anushka\NewWork\ISM\_nc\ERA5_SST_sst_K_monmean_7924_1.nc"
data = xr.open_dataset(sst_file_path)

# Step 2: Preprocess the data
# Assuming the dataset has a 'time' dimension and 'sst' variable
sst_data = data['sst']  # Replace 'sst' with the actual variable name in your file
sst_series = sst_data.mean(dim=['lat', 'lon']).values  # Take spatial average (if applicable)
time = pd.to_datetime(data['time'].values)

# Convert Kelvin to Celsius
sst_series_celsius = sst_series - 273.15  # SST in Celsius

# Normalize the SST data
scaler = MinMaxScaler(feature_range=(0, 1))
sst_series_normalized = scaler.fit_transform(sst_series_celsius.reshape(-1, 1)).flatten()

# Create a DataFrame for time series analysis
df = pd.DataFrame({'time': time, 'sst': sst_series_normalized}).dropna()

# Step 3: Split the data
train_size = int(len(df) * 0.8)
train, test = df['sst'][:train_size], df['sst'][train_size:]

# Step 4: Fit the autoregressive model
lag = 12  # Number of lags (you can tune this hyperparameter)
ar_model = AutoReg(train, lags=lag)
ar_model_fit = ar_model.fit()

# Print model summary
print(ar_model_fit.summary())

# Step 5: Make predictions
predictions = ar_model_fit.predict(start=len(train), end=len(train) + len(test) - 1, dynamic=False)

# Step 6: Evaluate the model
rmse = np.sqrt(mean_squared_error(test, predictions))
print(f"Root Mean Square Error: {rmse}")

# Step 7: Plot the results
sns.set_theme(style="darkgrid") # Use Seaborn's set_theme to apply the darkgrid style
plt.figure(figsize=(12, 8))
plt.plot(df['time'], df['sst'], label="Original Data", color='tab:blue', linewidth=2)  # Original data in blue
plt.plot(df['time'][train_size:], predictions, label="Predictions", color='tab:orange', linewidth=2, linestyle='--')  # Predictions in orange (dashed line)
plt.axvline(df['time'].iloc[train_size], color='black', linestyle='--', label="Train-Test Split", linewidth=2)  # Vertical line for train-test split
plt.fill_between(df['time'][train_size:], min(predictions), max(predictions), color='gray', alpha=0.1)  # Shading area between predictions

# Add annotations for visual clarity
plt.annotate("Train-Test Split", xy=(df['time'].iloc[train_size], 0.5), xytext=(df['time'].iloc[train_size], 0.6),
             arrowprops=dict(arrowstyle="->", color="black"), fontsize=12, color="black")

# Add labels and title
plt.xlabel("Time", fontsize=14)
plt.ylabel("Normalized SST (Celsius)", fontsize=14)
plt.title("Autoregressive Model on Normalized SST Data", fontsize=16)
plt.legend(fontsize=12)

# Improve the x-axis tick labels for better readability
plt.xticks(rotation=45)

# Show plot
plt.tight_layout()
plt.show()
