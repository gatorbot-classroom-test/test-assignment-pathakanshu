[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/Jg-nptBV)
# CS101: Data Structures

Activity 03: Data Cleaning and Advanced Plotting

## Assigned: Friday, 6th February 2026

## Due: END OF CLASS, Friday, 6th February 2026, by 10:00am via GitHub

![logo](graphics/heatmap.png)

## Table of contents
- [CS101: Data Structures](#cs101-data-structures)
  - [Assigned: Friday, 6th February 2026](#assigned-friday-6th-february-2026)
  - [Due: END OF CLASS, Friday, 6th February 2026, by 10:00am via GitHub](#due-end-of-class-friday-6th-february-2026-by-1000am-via-github)
  - [Table of contents](#table-of-contents)
  - [Deliverables](#deliverables)
  - [Project Goals](#project-goals)
  - [Introduction](#introduction)
    - [What You Will Build](#what-you-will-build)
    - [Key Concepts](#key-concepts)
  - [Part 1: Tutorial 1 - Weather Data Cleaning and Visualization](#part-1-tutorial-1---weather-data-cleaning-and-visualization)
  - [Part 2: Tutorial 2 - Interactive Equation Plotter](#part-2-tutorial-2---interactive-equation-plotter)
  - [Reflection Questions](#reflection-questions)
  - [Checking Your Work](#checking-your-work)

## Deliverables

You are to complete and push to your repository the following files:

- `tutorials/tutorial_01_weather_analysis/weather_plotter.py` - Completed Python source code
- `tutorials/tutorial_02_equation_plotter/equation_plotter.py` - Completed Python source code
- `writing/reflection.md` - Reflection document with answers to all questions

## Project Goals

- To practice using **sets** to remove duplicate data entries
- To master **lists** and **list comprehensions** for data filtering
- To utilize **dictionaries** for data aggregation and grouping
- To understand **dictionary comprehensions** for efficient data transformation
- To create **functions** that encapsulate data processing logic
- To build interactive visualizations including heatmaps, circular plots, and scatter plots
- To develop an equation plotter that processes user-entered algebraic expressions

![--- --- --- --- --- --- --- --- ---](graphics/div_bar.png)

## Introduction

### What You Will Build

In this activity, you will work with two sophisticated Python programs that demonstrate real-world data processing and visualization:

1. **Weather Data Analyzer**: A program that loads messy CSV weather data, cleans it using sets and dictionaries, then creates beautiful (just lovely!!) visualizations including heatmaps and circular plots.

2. **Mathematical Equation Plotter**: An interactive tool that allows users to enter algebraic equations (including trigonometric functions) which are then automatically plotted using the matplotlib library.

Both programs will use UV package manager to handle dependencies and create isolated environments.

### Key Concepts

- **Sets**: Remove duplicates and find unique values efficiently
- **Lists**: Store and manipulate sequences of data
- **Dictionaries**: Create key-value mappings for data aggregation
- **Comprehensions**: Write concise, efficient data transformations
- **Functions**: Organize code into reusable, testable components
- **Modules**: Import and use external libraries for advanced functionality

![--- --- --- --- --- --- --- --- ---](graphics/div_bar.png)

## Part 1: Tutorial 1 - Weather Data Cleaning and Visualization

In this tutorial, you will work with a weather dataset that contains duplicate entries, missing values, and inconsistencies. You will use sets to remove duplicates, dictionaries to aggregate data by location, and create multiple types of visualizations.

**Location**: [tutorials/tutorial_01_weather_analysis/](tutorials/tutorial_01_weather_analysis/)

**What you will do**:

1. Load CSV weather data with duplicate and messy entries
2. Use **sets** to identify and remove duplicate records
3. Use **dictionaries** to group data by city and calculate statistics
4. Use **list comprehensions** to filter invalid temperature readings
5. Create visualizations:
   - **Heatmap** showing temperature patterns across cities and months
   - **Circular plot** (polar plot) showing seasonal temperature variations
   - **Scatter plots** comparing temperature and humidity

**Getting Started**:

```bash
cd tutorials/tutorial_01_weather_analysis
uv init
uv add matplotlib pandas plotly seaborn numpy
uv run weather_plotter.py
```

**Key Learning**: This tutorial focuses on data cleaning using Python's built-in data structures before visualization. You will see how sets efficiently remove duplicates and dictionaries organize data for analysis.

![--- --- --- --- --- --- --- --- ---](graphics/div_bar.png)

## Part 2: Tutorial 2 - Interactive Equation Plotter

In this tutorial, you will build an interactive equation plotter that accepts algebraic expressions from users and generates beautiful plots. The program demonstrates list comprehensions, dictionary usage for storing functions, and modular code organization.

**Location**: [tutorials/tutorial_02_equation_plotter/](tutorials/tutorial_02_equation_plotter/)

**What you will do**:

1. Accept user input for mathematical equations (e.g., "x**2 + 2*x + 1")
2. Use **dictionaries** to store available mathematical functions (sin, cos, exp, log)
3. Use **list comprehensions** to generate x and y coordinate pairs efficiently
4. Create **functions** that handle equation parsing and plotting
5. Generate interactive plots with matplotlib showing multiple equations
6. Handle trigonometric functions (sin, cos, tan) and exponential functions

**Getting Started**:

```bash
cd tutorials/tutorial_02_equation_plotter
uv init
uv add matplotlib numpy
uv run equation_plotter.py
```

**Key Learning**: This tutorial demonstrates how to build a user-friendly program that processes text input, evaluates mathematical expressions safely, and creates professional visualizations.

![--- --- --- --- --- --- --- --- ---](graphics/div_bar.png)

## Reflection Questions

After completing both tutorials, answer the reflection questions in the `writing/reflection.md` file. These questions will help you think about data structures, data cleaning techniques, and the practical applications of what you've learned.

![--- --- --- --- --- --- --- --- ---](graphics/div_bar.png)

## Checking Your Work

To check if your work meets the assignment requirements, you can use GatorGrade:

```bash
gatorgrade --config config/gatorgrade.yml
```

This will automatically verify:

- All required files exist
- All TODO markers have been removed
- The reflection document is complete
- You have made at least 5 commits to your repository

**Note**: Make sure to commit your changes regularly throughout the activity using:

```bash
git add .
git commit -m "Descriptive message about your changes"
git push
```

Good luck, and enjoy exploring data cleaning and advanced plotting techniques!
