# Tutorial 1: Weather Data Cleaning and Visualization

This tutorial demonstrates data cleaning techniques using Python's built-in data structures (sets, lists, dictionaries) and creates advanced visualizations.

## Setup Instructions

1. Navigate to this directory:
   ```bash
   cd tutorials/tutorial_01_weather_analysis
   ```

2. Initialize the UV project:
   ```bash
   uv init
   ```

3. Add required dependencies:
   ```bash
   uv add matplotlib pandas plotly seaborn numpy
   ```

4. Run the program:
   ```bash
   uv run weather_plotter.py
   ```

## What You'll Learn

- **Sets**: Efficiently remove duplicate records from data
- **Dictionaries**: Group and aggregate data by categories (cities)
- **List Comprehensions**: Filter data based on conditions
- **Data Cleaning**: Prepare messy data for accurate analysis
- **Advanced Plotting**: Create heatmaps, circular plots, and scatter plots

## The Dataset

The `weather_data.csv` file contains weather readings for four cities (Pittsburgh, Philadelphia, New York, Boston) across 12 months. The data has intentional problems:
- **Duplicate entries**: Some records appear multiple times
- **Potential invalid readings**: Some temperatures might be outside reasonable ranges

Your job is to clean this data before visualization!

## Tasks

Complete all `TODO` sections in `weather_plotter.py`:

1. **remove_duplicates_with_sets()**: 
   - Create a set to track unique records
   - Use tuples as set elements (immutable and hashable)
   - Build a clean list of rows without duplicates

2. **calculate_city_statistics()**:
   - Create a dictionary to store temperature and humidity lists for each city
   - Populate the dictionary by iterating through the data
   - Use dictionary comprehension to calculate averages

3. **filter_valid_readings()**:
   - Use list comprehension to keep only valid temperature readings
   - Valid range: -50°F to 120°F (inclusive)

## Expected Output

When complete, the program will generate:
- `temperature_heatmap.png` - Heatmap showing temperature patterns
- `circular_temperature_plot.png` - Polar plot of seasonal variations
- `scatter_plot.png` - Temperature vs humidity comparison
- Console output showing data cleaning statistics

## Why This Matters

Real-world data is rarely clean! This tutorial teaches you:
- How to identify and remove duplicates efficiently
- How to filter invalid data before analysis
- How to aggregate data for statistical analysis
- How clean data leads to accurate visualizations

## Tips

- **Sets** are unordered collections of unique elements (perfect for deduplication)
- **Tuples** are immutable and can be added to sets (lists cannot)
- **Dictionary comprehensions** follow the pattern: `{key: value for item in iterable}`
- **List comprehensions** follow the pattern: `[item for item in iterable if condition]`
- Test frequently with `uv run weather_plotter.py` to check your progress

## Hints for TODOs

Need extra help? Here are detailed hints for each TODO in the code:

### TODO 1: `remove_duplicates_with_sets()` - Create empty set

**What you need to do**: Create an empty set to track which records we've already seen.

**Hint**: 
```python
unique_records = set()
```

**Why**: Sets are perfect for tracking uniqueness because they automatically prevent duplicates and checking if something is in a set is very fast (O(1) time complexity).

---

### TODO 2: `remove_duplicates_with_sets()` - Loop to remove duplicates

**What you need to do**: Iterate through the dataframe, create a tuple for each row, check if it's new, and if so, add it to both the set and the clean_rows list.

**Step-by-step hint**:
```python
for index, row in df.iterrows():
    # Step 1: Create a tuple with the important fields
    record = (row['city'], row['month'], row['temperature'], row['humidity'])
    
    # Step 2: Check if we've seen this record before
    if record not in unique_records:
        # Step 3: If it's new, add it to the set
        unique_records.add(record)
        # Step 4: Also add the full row to our clean list
        clean_rows.append(row)
```

**Key concepts**:
- We use a **tuple** (with parentheses) because sets can only contain immutable items
- The `not in` operator checks if the record is already in the set
- We only append to `clean_rows` if it's a new record

---

### TODO 3: `calculate_city_statistics()` - Create empty dictionary

**What you need to do**: Create an empty dictionary that will store lists of temperatures and humidity values for each city.

**Hint**:
```python
city_data = {}
```

**Why**: Dictionaries let us organize data by keys (city names). Each city will have its own sub-dictionary containing lists of temperatures and humidity values.

---

### TODO 4: `calculate_city_statistics()` - Populate dictionary

**What you need to do**: Loop through the dataframe and add temperature and humidity values to the appropriate city's lists.

**Step-by-step hint**:
```python
for index, row in df.iterrows():
    city = row['city']
    
    # If this is the first time we've seen this city, initialize its data structure
    if city not in city_data:
        city_data[city] = {'temps': [], 'humidity': []}
    
    # Add this row's data to the city's lists
    city_data[city]['temps'].append(row['temperature'])
    city_data[city]['humidity'].append(row['humidity'])
```

**Key concepts**:
- Check if the city exists in the dictionary before trying to append
- Initialize with empty lists for both temps and humidity
- Access nested dictionary values using multiple brackets: `city_data[city]['temps']`

---

### TODO 5: `calculate_city_statistics()` - Dictionary comprehension for averages

**What you need to do**: Use a dictionary comprehension to calculate average temperature and humidity for each city.

**Hint**:
```python
city_stats = {
    city: {
        'avg_temp': sum(data['temps']) / len(data['temps']),
        'avg_humidity': sum(data['humidity']) / len(data['humidity'])
    }
    for city, data in city_data.items()
}
```

**Breaking it down**:
- The outer structure: `{key: value for item in iterable}`
- The key is: `city` (the city name)
- The value is: another dictionary with `avg_temp` and `avg_humidity`
- `sum(data['temps'])` adds up all temperatures for that city
- Divide by `len(data['temps'])` to get the average
- `city_data.items()` gives us pairs of (city_name, city_data_dict)

---

### TODO 6: `filter_valid_readings()` - List comprehension for filtering

**What you need to do**: Use a list comprehension to keep only rows where temperature is between -50 and 120 (inclusive).

**Hint**:
```python
valid_rows = [row for index, row in df.iterrows() if -50 <= row['temperature'] <= 120]
```

**Breaking it down**:
- Basic pattern: `[item for item in source if condition]`
- `row` is what we want to keep
- `for index, row in df.iterrows()` loops through the dataframe
- `if -50 <= row['temperature'] <= 120` is our filter condition
- Python allows chained comparisons: `a <= b <= c` means "b is between a and c"

**Comparison to traditional loop**:
```python
# This list comprehension replaces this longer code:
valid_rows = []
for index, row in df.iterrows():
    if -50 <= row['temperature'] <= 120:
        valid_rows.append(row)
```
