import math
class Matrix:
    """
    A lightweight matrix class supporting mathematical,
    arithmetic, and statistical operations.

    The Matrix class provides matrix creation, arithmetic,
    matrix multiplication, transformations, and statistical
    functionalities using core Python.
    """

    def __init__(self, data):
        """
        Initialize a Matrix object.

        Args:
            data (list or tuple): A 2D collection of numeric values
                representing the matrix.

        Raises:
            ValueError: If the matrix is empty, rows have unequal
                lengths, or the matrix contains invalid dimensions.
            TypeError: If matrix elements are not numeric values.

        Notes:
            A defensive copy of the input data is maintained to
            prevent external modifications from affecting the matrix.
        """

        if not data:
            raise ValueError("Matrix cannot be empty")

        for row in data:

            if not isinstance(row, (list, tuple)):
                raise ValueError("Each row must be a list or tuple")
            
            if len(row) == 0:
                raise ValueError("Rows cannot be empty")
        
        length = len(data[0])
        
        for row in data:
        
            if len(row) != length:
                raise ValueError("All rows must have equal length")
        
            for value in row:
        
                if isinstance(value, bool):
                    raise TypeError("Boolean values are not allowed")
        
                if not isinstance(value, (int, float)):
                    raise TypeError("Matrix elements must be numeric")

                if isinstance(value, float) and not math.isfinite(value):
                    raise ValueError("Matrix elements must be finite")

        self.data = [list(row) for row in data]
        self.rows = len(data)
        self.columns = length
    
    def __str__(self):
        """Return a human-readable string representation of the matrix."""
        return "\n".join(str(row) for row in self.data)    
    
    def __getitem__(self, key):
        """Return the row at the specified index.

        Args:
            key (int): Index of the row to retrieve.

        Returns:
            list: The row at the specified index.

        Raises:
            TypeError: If the index is not an integer.
            IndexError: If the index is out of range.
        """
        if isinstance(key, bool) or not isinstance(key, int):
            raise TypeError("Invalid row index")
        if key < 0 or key >= self.rows:
            raise IndexError("Row index out of range")
        return self.data[key]
    
    def __len__(self):
        """Return the number of rows in the matrix."""
        return self.rows
    
    def __iter__(self):
        """Return an iterator over the matrix rows."""
        return iter(self.data)

    def __setitem__(self, key, value):
        """Replace a row at the specified index.
        Args:
            key (int): Index of the row to replace.
            value (list or tuple): New row values.
        Raises:
            TypeError: If the index or row type is invalid,
                or if row elements are non-numeric.
            IndexError: If the row index is out of range.
            ValueError: If the row length is incorrect
                or if any element is non-finite.
        """
        if isinstance(key,bool):
            raise TypeError("INVALID ASSIGNMENT ")
        if not isinstance(key ,int):
            raise TypeError("Invalid row index")
        if key <0 :
            raise IndexError(" row index  can't be negative ")
        
        if key >= self.rows :
            raise IndexError("invald row index")

        if not isinstance(value ,(list,tuple)):
            raise TypeError("Invalid row")
        if len(value)!=self.columns:
            raise ValueError("Numver of elements assigned are not equal to number of cloumns")
        for i in range (len(value)):
            if isinstance(value[i],bool):
                raise TypeError("Boolean values are not allowed")
            if not isinstance(value[i], (int ,float)):
                raise TypeError("matrice elements should be integer or float")
            if isinstance(value[i], float) and not math.isfinite(value[i]):
                raise ValueError("Non-finite values are not allowed")

        self.data[key] = list(value)

    def __repr__(self):
        """Return an unambiguous string representation of the Matrix object."""
        return f"Matrix({self.tolist()})"

    def __contains__(self, item):
        """Check whether a value exists in the matrix.

        Args:
            value (int or float): The value to search for.

        Returns:
            bool: True if the value exists, otherwise False.
        """
        for i in range(self.rows):
            for j in range(self.columns):
                if item == self.data[i][j]:
                    return True
        
        return False
        
        

        
        
        
    
    @property
    
    def shape(self):
        """Return the dimensions of the matrix as (rows, columns)."""
        return (self.rows,self.columns)
    @classmethod
    def zeros(cls, rows, columns):
        """Create a matrix filled with zeros.
        Args:
            rows (int): Number of rows.
            columns (int): Number of columns.
        Returns:
            Matrix: A matrix containing only zeros.
        Raises:
            TypeError: If dimensions are not integers.
            ValueError: If dimensions are not positive.
        """
        
        if isinstance(rows,bool):
            raise TypeError("number of rows  should be numeric not boolean ")

        if isinstance(columns,bool):
            raise TypeError("number of  columns should be numeric not boolean")
        
        if not isinstance(rows, int):
            raise TypeError("number of rows should be numeric")
        
        if not isinstance(columns, int):
            raise TypeError("number of columns should be numeric")
        
        
        
        if rows==0 or columns==0:
            raise ValueError("Number of rows or columns can't be zero ")
        
        if rows <0 :
            raise ValueError("Number of rows  can't be negative ")
        
        if columns<0:
            raise ValueError("Number of colums should not be negative ")

        
        
        data = [[0 for _ in range(columns)] for _ in range(rows)]
        return cls(data)
    
    def __add__(self, other):
        """Add two matrices element-wise.
        Args:
            other (Matrix): The matrix to add.
        Returns:
            Matrix: A new matrix containing the sum.

        Raises:
            TypeError: If the other operand is not a Matrix.
            ValueError: If matrix dimensions are not equal.
        """
        if not isinstance(other, Matrix):
            raise TypeError("Addition requires another Matrix")
        
        if(self.shape != other.shape):
            raise ValueError("Matrix dimensions must be equal for addition")
        
        result = [[self.data[i][j] + other.data[i][j] for j in range(self.shape[1])] for i in range(self.shape[0])]
        return Matrix(result)
    
    def __sub__(self, other):
        """Subtract another matrix element-wise.

        Args:
            other (Matrix): The matrix to subtract.

        Returns:
            Matrix: A new matrix containing the difference.
        Raises:
            TypeError: If the other operand is not a Matrix.
            ValueError: If matrix dimensions are not equal.
        """
        if not isinstance(other, Matrix):
            raise TypeError("Subtraction requires another Matrix")
            
        if(self.shape != other.shape):
            raise ValueError("Matrix dimensions must be equal for subtraction")
            
        result = [[self.data[i][j] - other.data[i][j] for j in range(self.shape[1])] for i in range(self.shape[0])]
        return Matrix(result)
    
    def __mul__(self, other):
        """Multiply every matrix element by a scalar."""
        if not isinstance(other, (int, float)) or isinstance(other, bool):
            raise TypeError("Scalar multiplication requires an int or float")
        if isinstance(other, float) and not math.isfinite(other):
            raise ValueError("Scalar must be finite")
        result = [[self.data[i][j]*other for j in range(self.shape[1])] for i in range(self.shape[0])]
        return Matrix(result)
    
    def __rmul__(self, other):
        """Support scalar multiplication when the scalar is on the left."""
        if not isinstance(other, (int, float)) or isinstance(other, bool):
            raise TypeError("Scalar multiplication requires an int or float")
        if isinstance(other, float) and not math.isfinite(other):
            raise ValueError("Scalar must be finite")
        result = [[other*self.data[i][j] for j in range(self.shape[1])] for i in range(self.shape[0])]
        return Matrix(result)
    
    def __eq__(self, other):
        """Check whether two matrices have equal dimensions and elements."""
        if not isinstance(other, Matrix):
            return False
        if(self.shape != other.shape):
            return False
        for i in range(self.shape[0]):
            for j in range(self.shape[1]) :
                if(self.data[i][j] != other.data[i][j]):
                    return False
        return True
    
    def __matmul__(self, other):
        """Perform matrix multiplication using the @ operator.
        Raises:
            TypeError: If the other operand is not a Matrix.
            ValueError: If matrix dimensions are incompatible.
        """
        if not isinstance(other, Matrix):
            raise TypeError("Matrix multiplication requires another Matrix")

        if self.columns != other.rows:
            raise ValueError("Matrix multiplication not possible for given input")
        result = Matrix.zeros(self.rows, other.columns)

        for i in range(self.rows):
            for j in range(other.columns):
                for k in range(self.columns):
                    result.data[i][j] += self.data[i][k] * other.data[k][j]
        
        return result
    
    def transpose(self):
        """Return the transpose of the matrix.
        Returns:
        Matrix: A new matrix with rows and columns interchanged.
        """
        
        result = [[self.data[j][i]  for j in range(self.shape[0])] for i in range(self.shape[1])]
        return Matrix(result)

    def trace(self):
        """Calculate the sum of the main diagonal elements.
        Returns:
            int or float: Sum of the main diagonal elements.
        Raises:
            ValueError: If the matrix is not square.
        """
        
        if(self.rows != self.columns):
            raise ValueError("Please Enter Square Matrice Becuase the trace of a matrix is defined only for square matrices")
        t=0
        for  i in range(self.rows):
            t+=self.data[i][i]
        return t
    
    @classmethod
    
    def identity(cls, rows, columns):
        """Create a square identity matrix.

            Args:
                rows (int): Number of rows.
                columns (int): Number of columns.
            Raises:
                ValueError: If rows and columns are not equal.
                TypeError: If dimensions are not integers.
                ValueError: If dimensions are not positive.
            Returns:
                Matrix: A square identity matrix .
        """
        if rows != columns:
            raise ValueError("Identity matrix is only defined for square matrices")
        result = cls.zeros(rows, columns)
        for i in range(rows):
            result[i][i] = 1
        return result
    
    def determinant(self):
        """Calculate the determinant using recursive Laplace expansion.

        Returns:
            int or float: The determinant of the matrix.

        Raises:
            ValueError: If the matrix is not square.
        """
        
        if(self.rows != self.columns):
            raise ValueError("Determinant is defined only for square matrices")
        if self.rows == 1:
            return self.data[0][0]

        if self.rows == 2:
            return self.data[0][0] * self.data[1][1] - self.data[0][1] * self.data[1][0]
    
        det = 0
        for col in range(self.rows):
            submatrix = [row[:col] + row[col+1:] for row in self.data[1:]]
            sign = (-1) ** col
            det += sign * self.data[0][col] * Matrix(submatrix).determinant()
        return det
    def inverse(self):
        """Calculate the inverse using Gauss-Jordan elimination with partial pivoting.
        Returns:
            Matrix: The inverse of the matrix.
        Raises:
        ValueError: If the matrix is not square or is singular.
        """
        
        if(self.rows != self.columns):
            raise ValueError("Please enter a square  matrix to find Inverse")
        
        
        n = len(self.data)
        

    
        aug = [
            [float(self.data[i][j]) for j in range(n)]
            + [1.0 if i == j else 0.0 for j in range(n)]
            for i in range(n)
        ]

        for col in range(n):

            pivot_row = max(range(col, n), key=lambda r: abs(aug[r][col]))
            if abs(aug[pivot_row][col]) < 1e-12:
                raise ValueError("Matrix is singular and cannot be inverted.")
            aug[col], aug[pivot_row] = aug[pivot_row], aug[col]

            pivot = aug[col][col]
            aug[col] = [val / pivot for val in aug[col]]

            for row in range(n):

                if row != col:
                    factor = aug[row][col]
                    aug[row] = [
                        aug[row][k] - factor * aug[col][k]
                        for k in range(2 * n)
                    ]
        result= [row[n:] for row in aug]
        return Matrix(result)

    def copy(self):
       """Return an independent copy of the matrix."""
       return Matrix(self.data)

    def tolist(self):
        """Return the matrix data as a new nested list."""
        return [list(row) for row in self.data]

    def count(self,item):
        """Count the occurrences of a specified element.

        Args:
            item: Element whose occurrences are to be counted.

        Returns:
            int: Number of occurrences.
        """
        count=0
        for i in range(self.rows):
            for j in range(self.columns):
                if item == self.data[i][j]:
                    count+=1
                
        return count

    def flatten(self):
        """Return all matrix elements as a single-dimensional list."""
        result=[]
        for i in range(self.rows):
            for j in range(self.columns):
                result.append(self.data[i][j])
        return result
    def reshape(self,new_rows,new_columns):
        """Reshape the matrix into the specified dimensions.

        Args:
            new_rows (int): Number of rows in the resulting matrix.
            new_columns (int): Number of columns in the resulting matrix.
        Returns:
            Matrix: A new matrix with the requested dimensions.
        Raises:
            TypeError: If dimensions are not integers.
            ValueError: If the total number of elements changes.
        """
        c= Matrix.zeros(new_rows,new_columns)
        if new_rows*new_columns != self.rows*self.columns:
            raise ValueError("number of elemenst should be same in both matrice ")
        b=self.flatten()
        k=0
        for i in range(new_rows):
            for j in range(new_columns):
                c[i][j]=b[k]
                k+=1
        return c
    def sum(self):
        """Calculate and return the sum of all matrix elements."""
        total=0
        for i in range(self.rows):
            for j in range(self.columns):
                total += self.data[i][j]
                    
        return total
    def mean(self):
        """Calculate and return the arithmetic mean of all matrix elements."""
        
        return self.sum()/(self.rows*self.columns)
    def min(self):
        """Return the smallest element in the matrix."""
        minimum_element=self.data[0][0]
        for i in range(self.rows):
            for j in range(self.columns):
                if self.data[i][j] < minimum_element:
                    minimum_element=self.data[i][j]
        return minimum_element
    def max(self):
        """Return the largest element in the matrix."""
        maximum_element=self.data[0][0]
        for i in range(self.rows):
            for j in range(self.columns):
                if self.data[i][j] > maximum_element:
                        maximum_element=self.data[i][j]
        return maximum_element

    def argmin(self):
        """Return the (row, column) index of the smallest element."""
        minimum_element=self.data[0][0]
        position=[0,0]
        for i in range(self.rows):
            for j in range(self.columns):
                if self.data[i][j] < minimum_element:
                    minimum_element=self.data[i][j]
                    position[0]=i
                    position[1]=j
        return tuple(position)
    def argmax(self):
        """Return the (row, column) index of the largest element."""
        maximum_element=self.data[0][0]
        position=[0,0]
        for i in range(self.rows):
            for j in range(self.columns):
                if self.data[i][j] > maximum_element:
                    maximum_element=self.data[i][j]
                    position[0]=i
                    position[1]=j
        return tuple(position)
    def row_sum(self,row):
        """Calculate the sum of elements in a specified row
        Args:
            row (int): Index of the row.
        Returns:
            int or float: Sum of the selected row.
        Raises:
            TypeError: If the row index is not an integer.
        IndexError: If the row index is out of range.
        """
        if isinstance(row,bool):
            raise TypeError("row index must be an integer not boolean")
       
        if not isinstance(row,int):
            raise TypeError("row index must be an integer")
        if row<0 or row>=self.rows:
            raise IndexError("Invalid row")
        total=0
        for i in range(self.columns):
            total+=self.data[row][i]
        return total
    def col_sum(self,column):
        """Calculate the sum of elements in a specified column.

        Args:
            column (int): Index of the column.

        Returns:
            int or float: Sum of the selected column.
        Raises:
            TypeError: If the column index is not an integer.
            IndexError: If the column index is out of range.
        """
        if isinstance(column,bool):
            raise TypeError("column index must be an integer not boolean")
                
        if not isinstance(column,int):
            raise TypeError("column index must be an integer")
        if column<0 or column>=self.columns:
            raise IndexError("Invalid column")
        total=0
        for i in range(self.rows):
            total+=self.data[i][column]
        return total
    def row_mean(self,row):
        """Calculate the arithmetic mean of elements in a specified row."""
        return self.row_sum(row)/self.columns
    def col_mean(self,column):
        """Calculate the arithmetic mean of elements in a specified column."""
        return self.col_sum(column)/self.rows
    def diagonal(self):
        """Return the main diagonal elements as a list."""
        diagonal_elements = []
        for i in range(min(self.rows, self.columns)):
            diagonal_elements.append(self.data[i][i])
        return diagonal_elements





                

    

      
        
        
