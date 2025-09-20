import requests
import pandas as pd
import matplotlib.pyplot as plt

# Extract the COVID-19 time series data from the public JSON API
url = "https://amishpr.github.io/covid19-usa/timeseries.json"
response = requests.get(url)
data = response.json()

# Prepare the data for a given state
def prepare_state_df(state_name):
    df = pd.DataFrame(data[state_name])
    df['date'] = pd.to_datetime(df['date'])

    # Convert cumulative cases and deaths to numeric, handling missing or malformed data
    df['cases'] = pd.to_numeric(df['cases'], errors='coerce').fillna(0).astype(int)
    df['deaths'] = pd.to_numeric(df['deaths'], errors='coerce').fillna(0).astype(int)

    # Set the date column as the index
    df.set_index('date', inplace=True)

    # Calculate daily new cases and deaths by differencing cumulative totals
    df['new_cases'] = df['cases'].diff().fillna(0)

    # Calculate new deaths and replace negative values with zero
    df['new_deaths'] = df['deaths'].diff().fillna(0)
    df['new_deaths'] = df['new_deaths'].apply(lambda x: max(x, 0))  # Ensure no negative new deaths

    return df

# Prepare dataframes for Wyoming and California
df_wy = prepare_state_df("Wyoming")
df_ca = prepare_state_df("California")

# Plot the COVID-19 trends comparison
plt.figure(figsize=(14, 10))

# Cumulative Cases
plt.subplot(2, 2, 1)
plt.plot(df_wy.index, df_wy['cases'], label='Wyoming', color='blue')
plt.plot(df_ca.index, df_ca['cases'], label='California', color='orange')
plt.title('Cumulative COVID-19 Cases')
plt.ylabel('Cases')
plt.legend()
plt.grid(True)

# Cumulative Deaths
plt.subplot(2, 2, 2)
plt.plot(df_wy.index, df_wy['deaths'], label='Wyoming', color='blue')
plt.plot(df_ca.index, df_ca['deaths'], label='California', color='orange')
plt.title('Cumulative COVID-19 Deaths')
plt.ylabel('Deaths')
plt.legend()
plt.grid(True)

# Daily New Cases
plt.subplot(2, 2, 3)
plt.plot(df_wy.index, df_wy['new_cases'], label='Wyoming', color='blue')
plt.plot(df_ca.index, df_ca['new_cases'], label='California', color='orange')
plt.title('Daily New Cases')
plt.ylabel('Cases')
plt.xlabel('Date')
plt.legend()
plt.grid(True)

# Daily New Deaths
plt.subplot(2, 2, 4)
plt.plot(df_wy.index, df_wy['new_deaths'], label='Wyoming', color='blue')
plt.plot(df_ca.index, df_ca['new_deaths'], label='California', color='orange')
plt.title('Daily New Deaths')
plt.ylabel('Deaths')
plt.xlabel('Date')
plt.legend()
plt.grid(True)

# Layout adjustment
plt.tight_layout()
plt.show()
