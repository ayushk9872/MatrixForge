# MatrixForge

### A Lightweight Matrix Library Built from Scratch in Python

MatrixForge is a Python-based matrix library developed from scratch using Object-Oriented Programming (OOP).

It provides fundamental matrix operations and mathematical functionalities, including matrix arithmetic, matrix multiplication, transpose, determinant, inverse, and statistical operations.

The project focuses on implementing matrix operations using core Python concepts without relying on external numerical libraries like NumPy.

## Features
## Technical Highlights

- Object-Oriented Design using Python classes and methods.
- Operator overloading for matrix arithmetic.
- Input validation and defensive copying.
- Custom matrix operations implemented without NumPy.
- Automated testing using pytest.

### Matrix Creation
- Create matrices using nested lists.
- Generate zero matrices using `zeros()`.
- Generate identity matrices using `identity()`.

### Matrix Arithmetic
- Matrix addition and subtraction.
- Scalar multiplication.
- Matrix multiplication.
- Matrix equality comparison.

### Matrix Operations
- Matrix transpose.
- Matrix trace.
- Matrix determinant.
- Matrix inverse.
- Matrix reshape.
- Matrix flatten.

### Statistical Operations
- Calculate sum, mean, minimum, and maximum.
- Find the positions of minimum and maximum elements.
- Calculate row-wise and column-wise sums.
- Calculate row-wise and column-wise means.

### Utility Methods
- Access and modify matrix elements.
- Iterate through matrix rows.
- Get matrix dimensions using `shape`.
- Create independent copies of matrices.
- Convert matrices into nested Python lists.
- Count elements and check element membership.

## Installation

MatrixForge is currently under development and is not yet published on PyPI.

### Clone the Repository

```bash
git clone https://github.com/ayushk9872/MatrixForge.git
cd MatrixForge
```

### Import the Matrix Class

```python
from matrix import Matrix
```

MatrixForge is implemented using core Python and does not require external numerical libraries such as NumPy.

## Usage

### Creating a Matrix

```python
from matrix import Matrix

A = Matrix([
    [1, 2],
    [3, 4]
])

B = Matrix([
    [5, 6],
    [7, 8]
])

print(A)
```

### Matrix Arithmetic

```python
# Addition
print(A + B)

# Subtraction
print(A - B)

# Scalar multiplication
print(A * 2)

# Matrix multiplication
print(A @ B)
```

### Mathematical Operations

```python
# Transpose
print(A.transpose())

# Determinant
print(A.determinant())

# Inverse
print(A.inverse())

# Trace
print(A.trace())
```

### Creating Special Matrices

```python
# Zero matrix
Z = Matrix.zeros(3, 3)

# Identity matrix
I = Matrix.identity(3, 3)

print(Z)
print(I)
```

## API Reference

The `Matrix` class provides the following methods and operations.

### 1. Matrix Creation

| Method | Description |
|---|---|
| `Matrix(data)` | Creates a matrix from nested lists or tuples. |
| `Matrix.zeros(rows, columns)` | Creates a zero matrix. |
|`Matrix.identity(rows, columns)` | Creates a square identity matrix. Both dimensions must be equal. |

### 2. Arithmetic Operations

| Operation | Description |
|---|---|
| `A + B` | Performs matrix addition. |
| `A - B` | Performs matrix subtraction. |
| `A * scalar` | Performs scalar multiplication. |
| `scalar * A` | Performs reverse scalar multiplication. |
| `A @ B` | Performs matrix multiplication. |
| `A == B` | Checks whether two matrices are equal. |

### 3. Mathematical Operations

| Method | Description |
|---|---|
| `transpose()` | Returns the transpose of a matrix. |
| `trace()` | Calculates the sum of diagonal elements of a square matrix. |
| `determinant()` | Calculates the determinant of a square matrix. |
| `inverse()` | Calculates the inverse of a square matrix. |
| `diagonal()` | Returns the diagonal elements of a matrix. |
| `reshape(new_rows, new_columns)` | Reshapes a matrix into specified dimensions. |
| `flatten()` | Converts matrix elements into a one-dimensional list. |

### Implementation Details

| Operation | Algorithm |
|---|---|
| Determinant | Recursive Laplace expansion |
| Matrix Inverse | Gauss-Jordan elimination with partial pivoting |
| Matrix Multiplication | Row-by-column multiplication |
| Matrix Transpose | Nested list transformation |

### 4. Statistical Operations

| Method | Description |
|---|---|
| `sum()` | Returns the sum of all matrix elements. |
| `mean()` | Calculates the mean of all matrix elements. |
| `min()` | Returns the minimum element. |
| `max()` | Returns the maximum element. |
| `argmin()` | Returns the position of the minimum element as a tuple. |
| `argmax()` | Returns the position of the maximum element as a tuple. |
| `row_sum(row)` | Calculates the sum of a specified row. |
| `col_sum(column)` | Calculates the sum of a specified column. |
| `row_mean(row)` | Calculates the mean of a specified row. |
| `col_mean(column)` | Calculates the mean of a specified column. |

### 5. Utility Methods and Properties

| Method / Property | Description |
|---|---|
| `shape` | Returns the dimensions of the matrix as a tuple. |
| `copy()` | Returns an independent copy of the matrix. |
| `tolist()` | Converts matrix data into nested Python lists. |
| `count(value)` | Counts occurrences of a specified element. |
| `len(A)` | Returns the number of rows. |
| `A[i]` | Accesses a specific matrix row. |
| `A[i] = values` | Modifies a specific matrix row. |
| `value in A` | Checks whether an element exists in the matrix. |
| `iter(A)` | Returns an iterator over matrix rows. |
| `str(A)` | Returns a readable string representation of the matrix. |
| `repr(A)` | Returns an unambiguous representation of the matrix. |


## Testing

MatrixForge uses **pytest** for automated testing.

The test suite covers:

- Matrix creation and input validation
- Matrix arithmetic operations
- Indexing and element modification
- Mathematical and statistical operations
- Edge cases and error handling
- Numerical accuracy of determinant and inverse calculations

### Run Tests

From the project root directory, execute:

```bash
py -m pytest -v
```

### Test Results

All **64 test cases pass successfully**.

```text
Current test status: 64 passed
```

## Project Structure

```text
MatrixForge/
│
├── tests/
│   └── test_matrix.py
│
├── .gitignore
├── README.md
└── matrix.py
```