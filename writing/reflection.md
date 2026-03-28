# Data Structures and Visualization Reflection

**Your Name**: Anshu Pathak 

## Instructions

Please use clear and meaningful language to respond to each of the following questions. Be specific and concise in your answers.

As you work through the questions, please replace the T0DO text with your answer. Otherwise the *GatorGrade* (the automatic assignment checker) will complain that questions have not been answered in your activity.

All submissions for this activity are to be made via GitHub. Please also submit your work with a minimum of five (5) commits to your repository. (Note: These five commits are to encourage good habits when using `Git` and `GitHub`.)

---

## Q1: Sets vs Lists for Data Cleaning

In Tutorial 1, you used a **set** to track unique weather records and remove duplicates. Explain why a set is more efficient for this task than using a list. What would happen if you tried to use a list instead to check for duplicates, and why would it be slower?

Becaues a set has a constant time complexity while using a list would involve using a loop and therefore a linear time complexity.

---

## Q2: Dictionary Comprehensions

Tutorial 1 required you to use a dictionary comprehension to calculate average temperatures and humidity for each city. Explain in your own words what a dictionary comprehension is and how it differs from a regular for loop. Give an example of when you might prefer to use a dictionary comprehension versus a traditional loop.

A dictionary comprehension is a way to create a dictionary in python. It is used to create a dictionary by iterating over a sequence and adding key-value pairs to the dictionary. It is more efficient than a regular for loop because it avoids the need for an explicit loop and the creation of an intermediate list. For example, if we have a list of tuples containing city names and their corresponding temperatures, we can use a dictionary comprehension to create a dictionary where the city names are the keys and the temperatures are the values

---

## Q3: List Comprehensions in Equation Plotting

In Tutorial 2, you used list comprehensions to evaluate equations for many x values efficiently. Describe how the list comprehension approach differs from writing a traditional for loop with `.append()`. Why might list comprehensions be considered more "Pythonic" (following Python best practices)?


List comprehensions are more concise and readable than traditional for loops with `.append()`. They are also more efficient because they avoid the need for an explicit loop and the creation of an intermediate list. For example, if we have a list of x values and we want to evaluate the equation y = x^2 for each x value, we can use a list comprehension to create a list of y values. This is more efficient than using a traditional for loop with `.append()` because it avoids the need for an explicit loop and the creation of an intermediate list.

---

(Did you remember to add your name to the top of this document?)
