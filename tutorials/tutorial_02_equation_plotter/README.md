# Tutorial 2: Interactive Equation Plotter

This tutorial demonstrates building an interactive mathematical equation plotter using dictionaries, list comprehensions, and functions.

## Setup Instructions

1. Navigate to this directory:
   ```bash
   cd tutorials/tutorial_02_equation_plotter
   ```

2. Initialize the UV project:
   ```bash
   uv init
   ```

3. Add required dependencies:
   ```bash
   uv add matplotlib numpy
   ```

4. Run the program:
   ```bash
   uv run equation_plotter.py
   ```

## What You'll Learn

- **Dictionaries**: Store mathematical functions for easy access
- **List Comprehensions**: Generate coordinate pairs efficiently
- **Functions**: Organize code into reusable, testable components
- **Modules**: Use numpy for mathematical operations
- **User Input**: Process and validate user-entered equations
- **Error Handling**: Safely evaluate mathematical expressions

## How It Works

The program:
1. Presents sample equations to help users understand the format
2. Asks the user to enter their own equation or see default examples
3. Generates x values across a range (e.g., -10 to 10)
4. Evaluates the equation for each x value using list comprehension
5. Creates beautiful plots with matplotlib
6. Optionally creates a comparison plot showing multiple equations

## Sample Equations

When you run the program, you'll see examples like:
- **Quadratic**: `x**2 - 4*x + 3`
- **Sine Wave**: `sin(x)`
- **Exponential**: `exp(-x**2)`
- **Trigonometric**: `2*cos(x) + sin(2*x)`

You can enter these directly or create your own!

## Tasks

Complete all `TODO` sections in `equation_plotter.py`:

1. **create_math_function_dictionary()**:
   - Create a dictionary mapping function names to numpy functions
   - Include: sin, cos, tan, exp, log, sqrt, pi

2. **generate_x_values()**:
   - Use numpy's linspace to create evenly spaced points
   - Convert to list using list comprehension

3. **evaluate_equation()**:
   - Use list comprehension to evaluate equation for each x value
   - Combine math_functions dictionary with current x value
   - Use eval() safely with restricted namespace

4. **get_sample_equations()**:
   - Create dictionary with at least 4 example equations
   - Include polynomial, trigonometric, and exponential examples

5. **create_comparison_plot()**:
   - Plot multiple equations on the same axes
   - Use a for loop to iterate through equations_data
   - Add proper labels and legend

## Expected Output

When complete, the program will:
- Show a menu of sample equations
- Accept user input for custom equations
- Generate individual plots for each equation
- Create a comparison plot showing multiple equations together
- Save all plots as PNG files with descriptive names

## Available Functions

You can use these in your equations:
- **Trigonometric**: `sin(x)`, `cos(x)`, `tan(x)`
- **Exponential**: `exp(x)` (e^x)
- **Logarithm**: `log(x)` (natural log)
- **Square root**: `sqrt(x)`
- **Constants**: `pi` (π ≈ 3.14159)
- **Operations**: `+`, `-`, `*`, `/`, `**` (power)

## Example Equations to Try

```python
# Simple polynomial
x**2 + 2*x + 1

# Trigonometric
sin(x) * cos(x)

# Exponential decay
exp(-x**2)

# Wave function
2*sin(3*x) + cos(x)

# Combined functions
x**2 * sin(x)

# Damped oscillation
exp(-0.1*x) * sin(x)
```

## Tips

- **Dictionary comprehensions** are useful but not required for this tutorial
- **List comprehensions** make evaluating equations very concise
- Use `eval()` carefully with a restricted namespace for security
- Test with simple equations first (like `x**2`) before trying complex ones
- The program handles errors gracefully, so don't worry about breaking it!
- Run `uv run equation_plotter.py` frequently to test your changes

## Security Note

This tutorial uses `eval()` to evaluate mathematical expressions. In production code, you would want to use a proper expression parser (like `ast.literal_eval()` or `sympy`). For this educational exercise, we restrict the namespace to only include safe mathematical functions.

## Hints for TODOs

Need extra help? Here are detailed hints for each TODO in the code:

### TODO 1: `create_math_function_dictionary()` - Create dictionary of math functions

**What you need to do**: Create a dictionary that maps function names (as strings) to their actual numpy function implementations.

**Complete hint**:
```python
math_functions = {
    'sin': np.sin,
    'cos': np.cos,
    'tan': np.tan,
    'exp': np.exp,
    'log': np.log,
    'sqrt': np.sqrt,
    'pi': np.pi
}

return math_functions
```

**Key concepts**:
- Dictionary keys are strings (function names): `'sin'`, `'cos'`, etc.
- Dictionary values are the actual functions: `np.sin`, `np.cos`, etc.
- Notice `pi` is a constant value, not a function
- We use `np.sin` instead of `math.sin` because numpy functions work with arrays
- Don't include parentheses after function names (we want the function itself, not a call to it)

---

### TODO 2: `generate_x_values()` - Create list of x values

**What you need to do**: Use numpy's `linspace` to create evenly spaced points, then convert to a list using list comprehension.

**Complete hint**:
```python
x_values = [x for x in np.linspace(start, end, num_points)]

return x_values
```

**Breaking it down**:
- `np.linspace(start, end, num_points)` creates an array of evenly spaced numbers
- For example: `np.linspace(-10, 10, 5)` gives `[-10, -5, 0, 5, 10]`
- The list comprehension `[x for x in ...]` converts the numpy array to a Python list
- `num_points` determines how many points to generate (more points = smoother curves)

**Alternative simpler version** (if you just want it to work):
```python
x_values = list(np.linspace(start, end, num_points))
return x_values
```

---

### TODO 3: `evaluate_equation()` - Evaluate equation with list comprehension

**What you need to do**: For each x value, evaluate the equation string and get the corresponding y value.

**Complete hint**:
```python
y_values = [eval(equation, {"__builtins__": {}}, {**math_functions, 'x': x}) for x in x_values]

return y_values
```

**Breaking it down** (this is the trickiest TODO!):

1. **List comprehension structure**: `[... for x in x_values]` means "do this for each x"

2. **The eval() function**: 
   - First argument: `equation` - the string to evaluate (e.g., "x**2 + 1")
   - Second argument: `{"__builtins__": {}}` - disable built-in functions for security
   - Third argument: `{**math_functions, 'x': x}` - the namespace (what variables are available)

3. **The namespace**:
   - `{**math_functions, 'x': x}` creates a dictionary containing:
     - All the math functions (sin, cos, etc.) via `**math_functions`
     - The current x value via `'x': x`
   - This lets the equation string access both math functions and the x variable

**Example walkthrough**:
- If equation is `"sin(x)"` and x is `3.14`:
- The namespace becomes `{'sin': np.sin, 'cos': np.cos, ..., 'x': 3.14}`
- eval() evaluates `"sin(x)"` which becomes `sin(3.14)` which becomes `np.sin(3.14)`
- The result is approximately `0.00159`

---

### TODO 4: `get_sample_equations()` - Create sample equations dictionary

**What you need to do**: Create a dictionary with at least 4 example equations that demonstrate different mathematical concepts.

**Complete hint**:
```python
samples = {
    'Quadratic': 'x**2 - 4*x + 3',
    'Sine Wave': 'sin(x)',
    'Exponential Decay': 'exp(-x**2)',
    'Cosine Wave': '2*cos(x) + sin(2*x)'
}

return samples
```

**Feel free to add more**:
```python
samples = {
    'Quadratic': 'x**2 - 4*x + 3',
    'Sine Wave': 'sin(x)',
    'Exponential Decay': 'exp(-x**2)',
    'Cosine Wave': '2*cos(x) + sin(2*x)',
    'Cubic Function': 'x**3 - 3*x**2 + 2*x',
    'Damped Oscillation': 'exp(-0.1*x) * sin(x)'
}

return samples
```

**Key concepts**:
- Keys are descriptive names (what the user sees)
- Values are equation strings (what gets evaluated)
- Equations must be valid Python expressions
- Use `**` for powers (not `^`)
- Functions like `sin`, `cos`, `exp` are available from the math_functions dictionary

---

### General Tips for All TODOs:

1. **Test incrementally**: After completing each TODO, run `uv run equation_plotter.py` to see if it works
2. **Start simple**: For `get_sample_equations()`, start with just 4 equations before adding more
3. **Read error messages**: Python error messages often tell you exactly what's wrong
4. **Use print statements**: Add `print(x_values)` or `print(math_functions)` to see what your variables contain
5. **Ask for help**: If stuck for more than 5 minutes, ask the instructor!
