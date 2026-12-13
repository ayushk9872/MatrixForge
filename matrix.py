import math
class Matrix:

    def __init__(self, data):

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
        return "\n".join(str(row) for row in self.data)    
    
    def __getitem__(self, key):
        return self.data[key]
    
    def __len__(self):
        return self.rows
    
    def __iter__(self):
        return iter(self.data)

    def __setitem__(self, key, value):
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
                raise ValueError("boolean values are given input for the matrice")
            if not isinstance(value[i], (int ,float)):
                raise TypeError("matrice elements should be integer or float")
            if isinstance(value[i], float) and not math.isfinite(value[i]):
                raise ValueError("Non-finite values are not allowed")

        self.data[key] = list(value)

    def __repr__(self):
        return f"Matrix({self.tolist()})"

    def __contains__(self, item):
        for i in range(self.rows):
            for j in range(self.columns):
                if item == self.data[i][j]:
                    return True
        
        return False
        
        

        
        
        
    
    @property
    
    def shape(self):
        return (self.rows,self.columns)
    @classmethod
    def zeros(cls, rows, columns):
        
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
        if not isinstance(other, Matrix):
            raise ValueError("Please enter a valid matrix")
        
        if(self.shape != other.shape):
            raise ValueError("ADDITION NOT POSSIBLE BBECUASE ORDER OF MATRICE ARE NOT EQUAL ")
        
        result = [[self.data[i][j] + other.data[i][j] for j in range(self.shape[1])] for i in range(self.shape[0])]
        return Matrix(result)
    
    def __sub__(self, other):
            if not isinstance(other, Matrix):
                raise ValueError("Please enter a valid matrix")
            
            if(self.shape != other.shape):
                raise ValueError("SUBTRACTION NOT POSSIBLE BBECUASE ORDER OF MATRICE ARE NOT EQUAL ")
            
            result = [[self.data[i][j] - other.data[i][j] for j in range(self.shape[1])] for i in range(self.shape[0])]
            return Matrix(result)
    
    def __mul__(self, other):
        if not isinstance(other, (int, float)) or isinstance(other, bool):
            raise TypeError("Scalar multiplication requires an int or float")
        result = [[self.data[i][j]*other for j in range(self.shape[1])] for i in range(self.shape[0])]
        return Matrix(result)
    
    def __rmul__(self, other):
        if not isinstance(other, (int, float)) or isinstance(other, bool):
            raise TypeError("Scalar multiplication requires an int or float")
        result = [[other*self.data[i][j] for j in range(self.shape[1])] for i in range(self.shape[0])]
        return Matrix(result)
    
    def __eq__(self, other):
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
        if not isinstance(self, Matrix):
            raise ValueError("Please enter a valid matrix")
        result = [[self.data[j][i]  for j in range(self.shape[0])] for i in range(self.shape[1])]
        return Matrix(result)

    def trace(self):
        if not isinstance(self, Matrix):
            raise ValueError("Please enter a valid matrix")
        if(self.rows != self.columns):
            raise ValueError("Please Enter Square Matrice Becuase the trace of a matrix is defined only for square matrices")
        t=0
        for  i in range(self.rows):
            t+=self.data[i][i]
        return t
    
    @classmethod
    
    def identity(cls, rows, columns):
        if rows != columns:
            raise ValueError("Identity matrix is only defined for square matrices")
        result = cls.zeros(rows, columns)
        for i in range(rows):
            result[i][i] = 1
        return result
    
    def determinant(self):
        if not isinstance(self, Matrix):
            raise ValueError("Please enter a valid matrix")
        if(self.rows != self.columns):
            raise ValueError("Please enter a square  matrix to find determinant")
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
        if not isinstance(self, Matrix):
            raise ValueError("Please enter a valid matrix")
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
       return Matrix(self.data)

    def tolist(self):
        return [list(row) for row in self.data]

    def count(self,item):
        count=0
        for i in range(self.rows):
            for j in range(self.columns):
                if item == self.data[i][j]:
                    count+=1
                
        return count

    def flatten(self):
        flatten=[]
        for i in range(self.rows):
            for j in range(self.columns):
                flatten.append(self.data[i][j])
        return flatten
    def reshape(self,new_rows,new_columns):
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
        total=0
        for i in range(self.rows):
            for j in range(self.columns):
                total += self.data[i][j]
                    
        return total
    def mean(self):
        
        return self.sum()/(self.rows*self.columns)
    def min(self):
        minimum_element=self.data[0][0]
        for i in range(self.rows):
            for j in range(self.columns):
                if self.data[i][j] < minimum_element:
                    minimum_element=self.data[i][j]
        return minimum_element
    def max(self):
        maximum_element=self.data[0][0]
        for i in range(self.rows):
            for j in range(self.columns):
                if self.data[i][j] > maximum_element:
                        maximum_element=self.data[i][j]
        return maximum_element

    def argmin(self):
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
        return self.row_sum(row)/self.columns
    def col_mean(self,column):
        return self.col_sum(column)/self.rows
    def diagonal(self):
        diagonal_elements = []
        for i in range(min(self.rows, self.columns)):
            diagonal_elements.append(self.data[i][i])
        return diagonal_elements





                

    

      
        
        
