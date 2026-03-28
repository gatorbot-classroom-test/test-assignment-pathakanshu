"""
Tutorial 1: Weather Data Cleaning and Visualization
====================================================

Name: Anshu Pathai k


This program demonstrates data cleaning using sets, lists, and dictionaries,
then creates advanced visualizations including heatmaps and circular plots.

Learning Objectives:
- Use sets to remove duplicate data entries
- Use dictionaries to aggregate and group data
- Use list comprehensions to filter and transform data
- Create heatmaps, circular plots, and scatter plots
- Understand the importance of data cleaning before analysis

Instructions:
- Complete all To-Do sections below
- Run the program using: uv run weather_plotter.py
- Observe how clean data produces better visualizations
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
# import plotly.graph_objects as go
import seaborn as sns


def load_weather_data(filename):
    """
    Load weather data from CSV file.
    This function is provided - no changes needed.

    Args:
        filename: Path to the CSV file

    Returns:
        DataFrame containing weather data
    """
    df = pd.read_csv(filename)
    print(f"✓ Loaded {len(df)} records from {filename}")
    return df


def remove_duplicates_with_sets(df):
    """
    Remove duplicate records using sets to track unique entries.

    Sets are perfect for this because they automatically handle uniqueness
    and provide O(1) lookup time.

    Args:
        df: DataFrame with potential duplicates

    Returns:
        DataFrame with duplicates removed
    """
    print("\n--- Removing Duplicates ---")
    original_count = len(df)

    # Create an empty set to track unique records
    unique_records = set()
    # List to store rows that are unique
    clean_rows = []

    # Iterate through each row in the dataframe
    # For each row, create a tuple of (city, month, temperature, humidity)
    # Check if this tuple is already in unique_records set
    # If not, add it to unique_records and append the row to clean_rows
    #
    # Pseudocode:
    # for index, row in df.iterrows():
    #     record = (row['city'], row['month'], row['temperature'], row['humidity'])
    #     if record not in unique_records:
    #         unique_records.add(record)
    #         clean_rows.append(row)

    # Your loop here
    for index, row in df.iterrows():
        record = (row["city"], row["month"], row["temperature"], row["humidity"])
        if record not in unique_records:
            unique_records.add(record)
            clean_rows.append(row)

    # Create new DataFrame from clean rows
    clean_df = pd.DataFrame(clean_rows)
    duplicates_removed = original_count - len(clean_df)

    print(f"Original records: {original_count}")
    print(f"Duplicates removed: {duplicates_removed}")
    print(f"Clean records: {len(clean_df)}")

    return clean_df


def calculate_city_statistics(df):
    """
    Calculate average temperature and humidity for each city using dictionaries.

    Dictionaries are ideal for grouping data by keys (cities in this case).

    Args:
        df: DataFrame with weather data

    Returns:
        Dictionary with city statistics
    """
    print("\n--- Calculating City Statistics ---")

    # Create a dictionary to store data for each city
    # Structure: {city_name: {'temps': [], 'humidity': []}}
    # Hint: city_data = {}
    city_data = {}

    # Iterate through the dataframe and populate city_data
    # For each row, get the city name
    # If city is not in city_data, initialize it with empty lists
    # Append temperature to city_data[city]['temps']
    # Append humidity to city_data[city]['humidity']
    #
    for index, row in df.iterrows():
        city = row["city"]
        if city not in city_data:
            city_data[city] = {"temps": [], "humidity": []}
        city_data[city]["temps"].append(row["temperature"])
        city_data[city]["humidity"].append(row["humidity"])

    # Calculate averages using dictionary comprehension
    # Create a new dictionary with city as key and another dict with avg_temp and avg_humidity
    # Hint: Use sum() and len() to calculate averages
    # Example: {city: {'avg_temp': sum(data['temps'])/len(data['temps']), ...} for city, data in city_data.items()}
    city_stats = {
        city: {
            "avg_temp": sum(data["temps"]) / len(data["temps"]),
            "avg_humidity": sum(data["humidity"]) / len(data["humidity"]),
        }
        for city, data in city_data.items()
    }

    # Print statistics
    for city, stats in city_stats.items():
        print(
            f"{city}: Avg Temp = {stats['avg_temp']:.1f}°F, Avg Humidity = {stats['avg_humidity']:.1f}%"
        )

    return city_stats


def filter_valid_readings(df):
    """
    Filter out invalid temperature readings using list comprehensions.

    Valid readings: temperature between -50 and 120 degrees F

    Args:
        df: DataFrame with weather data

    Returns:
        DataFrame with only valid readings
    """
    print("\n--- Filtering Valid Readings ---")
    original_count = len(df)

    # Use a list comprehension to filter valid temperature readings
    # Keep only rows where temperature is between -50 and 120 (inclusive)
    valid_rows = [row for _, row in df.iterrows() if -50 <= row["temperature"] <= 120]

    valid_df = pd.DataFrame(valid_rows)
    invalid_count = original_count - len(valid_df)

    print(f"Original records: {original_count}")
    print(f"Invalid readings removed: {invalid_count}")
    print(f"Valid records: {len(valid_df)}")

    return valid_df


def create_temperature_heatmap(df):
    """
    Create a heatmap showing temperature patterns across cities and months.
    This function is provided - no changes needed.

    Args:
        df: DataFrame with weather data
    """
    print("\n--- Creating Temperature Heatmap ---")

    # Pivot data for heatmap
    pivot_table = df.pivot_table(
        values="temperature", index="city", columns="month", aggfunc="mean"
    )

    # Define month order
    month_order = [
        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
        "December",
    ]

    # Reorder columns
    pivot_table = pivot_table.reindex(columns=month_order)

    # Create heatmap
    plt.figure(figsize=(14, 6))
    sns.heatmap(
        pivot_table,
        annot=True,
        fmt=".1f",
        cmap="RdYlBu_r",
        cbar_kws={"label": "Temperature (°F)"},
    )
    plt.title(
        "Average Temperature by City and Month", fontsize=16, fontweight="bold", pad=20
    )
    plt.xlabel("Month", fontsize=12)
    plt.ylabel("City", fontsize=12)
    plt.tight_layout()
    plt.savefig("temperature_heatmap.png", dpi=300, bbox_inches="tight")
    print("✓ Saved temperature_heatmap.png")
    plt.close()


def create_circular_temperature_plot(df):
    """
    Create a circular (polar) plot showing seasonal temperature variations.
    This function is provided - no changes needed.

    Args:
        df: DataFrame with weather data
    """
    print("\n--- Creating Circular Temperature Plot ---")

    # Calculate average temperature by month
    month_order = [
        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
        "December",
    ]

    monthly_avg = df.groupby("month")["temperature"].mean()
    monthly_avg = monthly_avg.reindex(month_order)

    # Convert months to angles (in radians)
    angles = np.linspace(0, 2 * np.pi, len(month_order), endpoint=False).tolist()

    # Complete the circle
    temperatures = monthly_avg.tolist()
    angles += angles[:1]
    temperatures += temperatures[:1]

    # Create polar plot
    fig, ax = plt.subplots(figsize=(10, 10), subplot_kw=dict(projection="polar"))
    ax.plot(angles, temperatures, "o-", linewidth=2, color="#FF6B6B", markersize=8)
    ax.fill(angles, temperatures, alpha=0.25, color="#FF6B6B")
    ax.set_theta_offset(np.pi / 2)
    ax.set_theta_direction(-1)
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(month_order)
    ax.set_ylim(0, max(temperatures) * 1.1)
    ax.set_title(
        "Seasonal Temperature Variation\n(Circular Plot)",
        fontsize=16,
        fontweight="bold",
        pad=20,
    )
    ax.grid(True)
    plt.tight_layout()
    plt.savefig("circular_temperature_plot.png", dpi=300, bbox_inches="tight")
    print("✓ Saved circular_temperature_plot.png")
    plt.close()


def create_scatter_plot(df):
    """
    Create scatter plot comparing temperature and humidity.
    This function is provided - no changes needed.

    Args:
        df: DataFrame with weather data
    """
    print("\n--- Creating Scatter Plot ---")

    plt.figure(figsize=(12, 7))
    cities = df["city"].unique()
    colors = ["#FF6B6B", "#4ECDC4", "#45B7D1", "#FFA07A"]

    for i, city in enumerate(cities):
        city_data = df[df["city"] == city]
        plt.scatter(
            city_data["temperature"],
            city_data["humidity"],
            label=city,
            alpha=0.6,
            s=100,
            color=colors[i % len(colors)],
        )

    plt.xlabel("Temperature (°F)", fontsize=12)
    plt.ylabel("Humidity (%)", fontsize=12)
    plt.title("Temperature vs Humidity by City", fontsize=16, fontweight="bold")
    plt.legend(title="City", fontsize=10)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("scatter_plot.png", dpi=300, bbox_inches="tight")
    print("✓ Saved scatter_plot.png")
    plt.close()


def main():
    """
    Main function to coordinate data cleaning and visualization.
    This function is provided - no changes needed.
    """
    print("=" * 60)
    print("Weather Data Cleaning and Visualization")
    print("=" * 60)

    # Load data
    df = load_weather_data("weather_data.csv")

    # Clean data using sets, lists, and dictionaries
    df = remove_duplicates_with_sets(df)
    df = filter_valid_readings(df)
    city_stats = calculate_city_statistics(df)

    # Create visualizations
    create_temperature_heatmap(df)
    create_circular_temperature_plot(df)
    create_scatter_plot(df)

    print("\n" + "=" * 60)
    print("✓ All visualizations created successfully!")
    print("Check your directory for PNG files.")
    print("=" * 60)


if __name__ == "__main__":
    main()
