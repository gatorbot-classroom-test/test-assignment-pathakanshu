"""
Tutorial 2: Interactive Equation Plotter
=========================================

Name: Anshu Pathak

This program creates an interactive equation plotter that accepts user input
for mathematical equations and generates beautiful plots.

Learning Objectives:
- Use dictionaries to store and access mathematical functions
- Use list comprehensions to generate coordinate pairs efficiently
- Create functions that encapsulate plotting logic
- Work with numpy for mathematical operations
- Process user input and evaluate expressions safely
- Handle trigonometric and exponential functions

Instructions:
- Complete all To-Do sections below
- Run the program using: uv run equation_plotter.py
- Enter equations when prompted (or press Enter for examples)
- Observe how your equations are plotted
"""

from math import cos, exp, log, pi, sin, sqrt, tan

import matplotlib.pyplot as plt
import numpy as np


def create_math_function_dictionary():
    """
    Create a dictionary of available mathematical functions.

    This dictionary allows users to use function names in their equations.

    Returns:
        Dictionary mapping function names to actual functions
    """
    # Create and return a dictionary with mathematical functions
    # Include: sin, cos, tan, exp, log, sqrt and Pi constant

    # Hint (do something with the following two lines!):
    # {'sin': np.sin, 'cos': np.cos, 'tan': np.tan, 'exp': np.exp, 'log': np.log, 'sqrt': np.sqrt, 'pi': np.pi}
    math_functions = {
        "sin": np.sin,
        "cos": np.cos,
        "tan": np.tan,
        "exp": np.exp,
        "log": np.log,
        "sqrt": np.sqrt,
        "pi": np.pi,
    }

    return math_functions


def generate_x_values(start, end, num_points):
    """
    Generate x values for plotting using list comprehension.

    Args:
        start: Starting x value
        end: Ending x value
        num_points: Number of points to generate

    Returns:
        List of x values
    """
    # Use numpy's linspace to create evenly spaced points
    # Hint: Build your list comprehension
    # Do this -> x
    # For this collection ->  for x in np.linspace(start, end, num_points)
    #
    x_values = [x for x in np.linspace(start, end, num_points)]
    return x_values


def evaluate_equation(equation, x_values, math_functions):
    """
    Evaluate a mathematical equation for given x values.

    Args:
        equation: String containing the equation (e.g., "x**2 + 2*x + 1")
        x_values: List of x values
        math_functions: Dictionary of available math functions

    Returns:
        List of y values corresponding to x values
    """
    # Use list comprehension to evaluate the equation for each x
    # Hint: Build you list comprehension
    # Do this -> eval(equation, {"__builtins__": {}}, {**math_functions, 'x': x})
    # For this collection ->  for x in x_values

    y_values = [
        eval(equation, {"__builtins__": {}}, {**math_functions, "x": x})
        for x in x_values
    ]

    return y_values


def get_sample_equations():
    """
    Return a dictionary of sample equations for users to try.

    Returns:
        Dictionary with equation names and formulas
    """
    # Create a dictionary with at least 4 sample equations
    # Include a mix of polynomial, trigonometric, and exponential functions
    #
    # Hint (do something with the following lines!):
    # {
    # 'Quadratic': 'x**2 - 4*x + 3',
    # 'Sine Wave': 'sin(x)',
    # 'Exponential Decay': 'exp(-x**2)',
    # 'Cosine Wave': 'cos(2*pi*x)'
    # }
    samples = {
        'Quadratic': 'x**2 - 4*x + 3',
        'Sine Wave': 'sin(x)',
        'Exponential Decay': 'exp(-x**2)',
        'Cosine Wave': 'cos(2*pi*x)'
    }

    return samples


def display_sample_equations():
    """
    Display sample equations to help users understand the format.
    This function is provided - no changes needed.
    """
    samples = get_sample_equations()
    print("\n" + "=" * 60)
    print("Sample Equations You Can Try:")
    print("=" * 60)
    for name, equation in samples.items():
        print(f"  {name:20s} : {equation}")
    print("=" * 60)


def plot_equation(equation, x_values, y_values, title, color="blue"):
    """
    Create a plot for a single equation.
    This function is provided - no changes needed.

    Args:
        equation: The equation string
        x_values: List of x coordinates
        y_values: List of y coordinates
        title: Plot title
        color: Line color
    """
    plt.figure(figsize=(12, 7))
    plt.plot(x_values, y_values, color=color, linewidth=2.5, label=f"y = {equation}")
    plt.axhline(y=0, color="k", linestyle="-", alpha=0.3, linewidth=0.5)
    plt.axvline(x=0, color="k", linestyle="-", alpha=0.3, linewidth=0.5)
    plt.grid(True, alpha=0.3)
    plt.xlabel("x", fontsize=12)
    plt.ylabel("y", fontsize=12)
    plt.title(title, fontsize=16, fontweight="bold", pad=20)
    plt.legend(fontsize=11)
    plt.tight_layout()

    # Create safe filename
    safe_title = (
        title.replace(" ", "_").replace("(", "").replace(")", "").replace("/", "_")
    )
    filename = f"{safe_title}.png"
    plt.savefig(filename, dpi=300, bbox_inches="tight")
    print(f"✓ Saved {filename}")
    plt.close()


def create_comparison_plot(equations_data):
    """
    Create a plot comparing multiple equations.

    Args:
        equations_data: List of tuples (equation, x_values, y_values, color)
    """
    # Create figure and plot all equations
    plt.figure(figsize=(14, 8))

    # Loop through equations and plot each one
    for equation, x_vals, y_vals, color in equations_data:
        plt.plot(x_vals, y_vals, color=color, linewidth=2, label=f"y = {equation}")

    # Add finishing touches
    plt.axhline(y=0, color="k", linestyle="-", alpha=0.3, linewidth=0.5)
    plt.axvline(x=0, color="k", linestyle="-", alpha=0.3, linewidth=0.5)
    plt.grid(True, alpha=0.3)
    plt.xlabel("x", fontsize=12)
    plt.ylabel("y", fontsize=12)
    plt.title("Equation Comparison", fontsize=16, fontweight="bold", pad=20)
    plt.legend(fontsize=10)
    plt.tight_layout()
    plt.savefig("equation_comparison.png", dpi=300, bbox_inches="tight")
    print(f"✓ Saved equation_comparison.png")
    plt.close()


def get_user_equation():
    """
    Get equation input from user with helpful prompts.
    This function is provided - no changes needed.

    Returns:
        User's equation string or None
    """
    print("\n" + "-" * 60)
    print("Enter a mathematical equation in terms of x")
    print("Available functions: sin, cos, tan, exp, log, sqrt")
    print("Available constants: pi")
    print("Examples:")
    print("  - x**2 + 2*x + 1")
    print("  - sin(x) * cos(x)")
    print("  - exp(-x**2)")
    print("  - 3*sin(2*pi*x)")
    print("\nPress Enter without typing to see default examples")
    print("-" * 60)

    equation = input("Enter equation: ").strip()
    return equation if equation else None


def run_default_examples():
    """
    Run and plot the default example equations.
    This function is provided - no changes needed.
    """
    print("\n" + "=" * 60)
    print("Running Default Examples")
    print("=" * 60)

    # Get sample equations
    samples = get_sample_equations()

    # Get math functions
    math_functions = create_math_function_dictionary()

    # Generate x values
    x_values = generate_x_values(-10, 10, 500)

    # Store data for comparison plot
    equations_data = []
    colors = ["#FF6B6B", "#4ECDC4", "#45B7D1", "#FFA07A", "#96CEB4", "#DDA15E"]

    # Plot each sample equation
    for i, (name, equation) in enumerate(samples.items()):
        try:
            print(f"\nPlotting: {name}")
            y_values = evaluate_equation(equation, x_values, math_functions)
            color = colors[i % len(colors)]
            plot_equation(equation, x_values, y_values, name, color)
            equations_data.append((equation, x_values, y_values, color))
        except Exception as e:
            print(f"✗ Error plotting {name}: {e}")

    # Create comparison plot
    if equations_data:
        print("\nCreating comparison plot...")
        create_comparison_plot(equations_data)


def run_user_mode():
    """
    Interactive mode where user enters their own equations.
    This function is provided - no changes needed.
    """
    print("\n" + "=" * 60)
    print("Interactive Equation Plotter")
    print("=" * 60)

    # Get math functions
    math_functions = create_math_function_dictionary()

    # Get user equation
    equation = get_user_equation()

    if equation is None:
        print("\nNo equation entered. Running default examples instead...")
        run_default_examples()
        return

    try:
        print(f"\nPlotting: y = {equation}")

        # Generate x values
        x_values = generate_x_values(-10, 10, 500)

        # Evaluate equation
        y_values = evaluate_equation(equation, x_values, math_functions)

        # Create plot
        plot_equation(
            equation, x_values, y_values, f"Plot of y = {equation}", "#FF6B6B"
        )

        print("\n" + "=" * 60)
        print("✓ Plotting complete!")
        print("=" * 60)

    except Exception as e:
        print(f"\n✗ Error: {e}")
        print("Please check your equation syntax and try again.")


def main():
    """
    Main function to run the equation plotter.
    This function is provided - no changes needed.
    """
    print("\n" + "=" * 70)
    print(" " * 20 + "EQUATION PLOTTER")
    print("=" * 70)

    # Display sample equations
    display_sample_equations()

    # Ask user for mode
    print("\nWould you like to:")
    print("  1. Enter your own equation")
    print("  2. See default examples")

    choice = input(
        "\nEnter choice (1 or 2, or press Enter for default examples): "
    ).strip()

    if choice == "1":
        run_user_mode()
    else:
        run_default_examples()

    print("\n" + "=" * 70)
    print("Thank you for using the Equation Plotter!")
    print("=" * 70 + "\n")


if __name__ == "__main__":
    main()
