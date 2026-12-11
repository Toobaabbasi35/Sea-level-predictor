
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import linregress


def draw_plot():

    # 1. Import the dataset
    df = pd.read_csv('CSIRO_Alt_seas_inc.csv')

    # 2. Convert Time into dates
    df['Time'] = pd.to_datetime(df['Time'], format='%Y-%b')

    # 3. Extract year and decimal year
    df['Year'] = (
        df['Time'].dt.year +
        (df['Time'].dt.month - 1) / 12
    )

    # 4. Convert sea level from millimetres to inches
    df['Sea Level'] = df['GMSL (monthly)'] / 25.4

    # Remove missing values
    df = df.dropna(subset=['Year', 'Sea Level'])

    # 5. Create scatter plot
    fig, ax = plt.subplots(figsize=(12, 6))

    ax.scatter(
        df['Year'],
        df['Sea Level'],
        color='blue',
        s=12,
        label='Monthly Sea Level'
    )

    # 6. First line of best fit using all available data
    slope, intercept, r_value, p_value, std_err = linregress(
        df['Year'],
        df['Sea Level']
    )

    years = np.arange(df['Year'].min(), 2051)

    predictions = intercept + slope * years

    ax.plot(
        years,
        predictions,
        color='red',
        label='Overall Trend'
    )

    # 7. Second line of best fit using data from 2000 onwards
    recent_df = df[df['Year'] >= 2000]

    slope, intercept, r_value, p_value, std_err = linregress(
        recent_df['Year'],
        recent_df['Sea Level']
    )

    recent_years = np.arange(2000, 2051)

    recent_predictions = intercept + slope * recent_years

    ax.plot(
        recent_years,
        recent_predictions,
        color='green',
        label='Trend Since 2000'
    )

    # 8. Add title and labels
    ax.set_title('Rise in Sea Level')
    ax.set_xlabel('Year')
    ax.set_ylabel('Sea Level (inches)')

    ax.legend()
    ax.grid(True)

    # 9. Save and return graph
    fig.savefig('sea_level_plot.png')

    return fig


# Display graph in Google Colab
draw_plot()
plt.show()
