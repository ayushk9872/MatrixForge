import pytest
from matrix import Matrix
def test_matrix_sum():
    A = Matrix([[1, 2], [3, 4]])
    assert A.sum() == 10

def test_matrix_mean():
    A = Matrix([[1, 2], [3, 4]])
    assert A.mean() == 2.5

def test_matrix_shape():
    A = Matrix([[1, 2, 3], [4, 5, 6]])
    assert A.shape == (2, 3)


def test_empty_matrix():
    with pytest.raises(ValueError):
        Matrix([])


def test_unequal_rows():
    with pytest.raises(ValueError):
        Matrix([[1, 2], [3]])


def test_invalid_element():
    with pytest.raises(TypeError):
        Matrix([[1, 2], [3, "hello"]])


def test_boolean_element():
    with pytest.raises(TypeError):
        Matrix([[1, 2], [3, True]])


def test_non_finite_element():
    with pytest.raises(ValueError):
        Matrix([[1, 2], [3, float("inf")]])


def test_defensive_copy():
    data = [[1, 2], [3, 4]]
    A = Matrix(data)

    data[0][0] = 100

    assert A[0][0] == 1
def test_matrix_addition():
    A = Matrix([[1, 2], [3, 4]])
    B = Matrix([[5, 6], [7, 8]])

    C = A + B

    assert C.tolist() == [[6, 8], [10, 12]]


def test_matrix_subtraction():
    A = Matrix([[5, 6], [7, 8]])
    B = Matrix([[1, 2], [3, 4]])

    C = A - B

    assert C.tolist() == [[4, 4], [4, 4]]


def test_scalar_multiplication():
    A = Matrix([[1, 2], [3, 4]])

    assert (A * 3).tolist() == [[3, 6], [9, 12]]


def test_reverse_scalar_multiplication():
    A = Matrix([[1, 2], [3, 4]])

    assert (3 * A).tolist() == [[3, 6], [9, 12]]


def test_matrix_equality():
    A = Matrix([[1, 2], [3, 4]])
    B = Matrix([[1, 2], [3, 4]])

    assert A == B


def test_matrix_inequality():
    A = Matrix([[1, 2], [3, 4]])
    B = Matrix([[1, 2], [3, 5]])

    assert A != B


def test_matrix_multiplication():
    A = Matrix([[1, 2], [3, 4]])
    B = Matrix([[5, 6], [7, 8]])

    C = A @ B

    assert C.tolist() == [[19, 22], [43, 50]]
def test_addition_dimension_mismatch():
    A = Matrix([[1, 2], [3, 4]])
    B = Matrix([[1, 2, 3], [4, 5, 6]])

    with pytest.raises(ValueError):
        A + B


def test_subtraction_dimension_mismatch():
    A = Matrix([[1, 2], [3, 4]])
    B = Matrix([[1, 2, 3], [4, 5, 6]])

    with pytest.raises(ValueError):
        A - B


def test_matrix_multiplication_dimension_mismatch():
    A = Matrix([[1, 2], [3, 4]])
    B = Matrix([[1, 2], [3, 4], [5, 6]])

    with pytest.raises(ValueError):
        A @ B


def test_scalar_boolean_rejection():
    A = Matrix([[1, 2], [3, 4]])

    with pytest.raises(TypeError):
        A * True
def test_getitem():
    A = Matrix([[1, 2], [3, 4]])
    assert A[0] == [1, 2]


def test_setitem():
    A = Matrix([[1, 2], [3, 4]])
    A[0] = [5, 6]
    assert A.tolist() == [[5, 6], [3, 4]]


def test_setitem_invalid_length():
    A = Matrix([[1, 2], [3, 4]])

    with pytest.raises(ValueError):
        A[0] = [5, 6, 7]


def test_matrix_length():
    A = Matrix([[1, 2], [3, 4], [5, 6]])
    assert len(A) == 3


def test_matrix_iteration():
    A = Matrix([[1, 2], [3, 4]])
    assert list(A) == [[1, 2], [3, 4]]


def test_contains():
    A = Matrix([[1, 2], [3, 4]])
    assert 3 in A
    assert 10 not in A


def test_count():
    A = Matrix([[1, 2], [2, 4]])
    assert A.count(2) == 2


def test_flatten():
    A = Matrix([[1, 2], [3, 4]])
    assert A.flatten() == [1, 2, 3, 4]


def test_reshape():
    A = Matrix([[1, 2], [3, 4]])
    B = A.reshape(1, 4)
    assert B.tolist() == [[1, 2, 3, 4]]


def test_copy():
    A = Matrix([[1, 2], [3, 4]])
    B = A.copy()

    B[0] = [9, 9]

    assert A.tolist() == [[1, 2], [3, 4]]


def test_tolist_independence():
    A = Matrix([[1, 2], [3, 4]])
    data = A.tolist()

    data[0][0] = 100

    assert A[0][0] == 1
def test_transpose():
    A = Matrix([[1, 2, 3], [4, 5, 6]])

    assert A.transpose().tolist() == [
        [1, 4],
        [2, 5],
        [3, 6]
    ]


def test_trace():
    A = Matrix([[1, 2], [3, 4]])

    assert A.trace() == 5


def test_determinant():
    A = Matrix([[1, 2], [3, 4]])

    assert A.determinant() == -2


def test_inverse():
    A = Matrix([[1, 2], [3, 4]])
    B = A.inverse()

    assert abs(B[0][0] - (-2)) < 1e-9
    assert abs(B[0][1] - 1) < 1e-9
    assert abs(B[1][0] - 1.5) < 1e-9
    assert abs(B[1][1] - (-0.5)) < 1e-9


def test_diagonal():
    A = Matrix([[1, 2, 3], [4, 5, 6]])

    assert A.diagonal() == [1, 5]


def test_argmin():
    A = Matrix([[5, 2, 9], [1, 7, 3]])

    assert A.argmin() == (1, 0)


def test_argmax():
    A = Matrix([[5, 2, 9], [1, 7, 3]])

    assert A.argmax() == (0, 2)


def test_row_sum():
    A = Matrix([[1, 2, 3], [4, 5, 6]])

    assert A.row_sum(0) == 6


def test_column_sum():
    A = Matrix([[1, 2, 3], [4, 5, 6]])

    assert A.col_sum(1) == 7


def test_row_column_mean():
    A = Matrix([[1, 2, 3], [4, 5, 6]])

    assert A.row_mean(0) == 2
    assert A.col_mean(1) == 3.5
def test_singular_matrix_inverse():
    A = Matrix([[1, 2], [2, 4]])

    with pytest.raises(ValueError):
        A.inverse()


def test_non_square_matrix_inverse():
    A = Matrix([[1, 2, 3], [4, 5, 6]])

    with pytest.raises(ValueError):
        A.inverse()


def test_non_square_matrix_trace():
    A = Matrix([[1, 2, 3], [4, 5, 6]])

    with pytest.raises(ValueError):
        A.trace()


def test_determinant_non_square():
    A = Matrix([[1, 2, 3], [4, 5, 6]])

    with pytest.raises(ValueError):
        A.determinant()


def test_zeros_invalid_dimensions():
    with pytest.raises(ValueError):
        Matrix.zeros(0, 3)


def test_identity():
    A = Matrix.identity(3, 3)

    assert A.tolist() == [
        [1, 0, 0],
        [0, 1, 0],
        [0, 0, 1]
    ]


def test_negative_row_index():
    A = Matrix([[1, 2], [3, 4]])

    with pytest.raises(IndexError):
        A.row_sum(-1)


def test_negative_column_index():
    A = Matrix([[1, 2], [3, 4]])

    with pytest.raises(IndexError):
        A.col_sum(-1)
def test_reshape_invalid_size():
    A = Matrix([[1, 2], [3, 4]])

    with pytest.raises(ValueError):
        A.reshape(3, 2)


def test_identity_non_square():
    with pytest.raises(ValueError):
        Matrix.identity(2, 3)


def test_determinant_1x1():
    A = Matrix([[7]])

    assert A.determinant() == 7


def test_matrix_equality_different_shapes():
    A = Matrix([[1, 2]])
    B = Matrix([[1], [2]])

    assert A != B


def test_min_max():
    A = Matrix([[5, 2], [9, 1]])

    assert A.min() == 1
    assert A.max() == 9
def test_determinant_2x2():
    A = Matrix([[4, 7],
                [2, 6]])

    assert A.determinant() == 10


def test_determinant_row_swap():
    A = Matrix([[0, 1],
                [1, 0]])

    assert A.determinant() == -1


def test_inverse_identity():
    A = Matrix.identity(3, 3)

    assert A.inverse().tolist() == [
        [1.0, 0.0, 0.0],
        [0.0, 1.0, 0.0],
        [0.0, 0.0, 1.0]
    ]


def test_inverse_product():
    A = Matrix([[4, 7],
                [2, 6]])

    result = A @ A.inverse()

    expected = Matrix.identity(2, 2)

    for i in range(2):
        for j in range(2):
            assert abs(result[i][j] - expected[i][j]) < 1e-9
def test_zeros_negative_dimensions():
    with pytest.raises(ValueError):
        Matrix.zeros(-2, 3)


def test_zeros_boolean_dimensions():
    with pytest.raises(TypeError):
        Matrix.zeros(True, 3)


def test_reshape_invalid_dimensions():
    A = Matrix([[1, 2], [3, 4]])

    with pytest.raises(ValueError):
        A.reshape(-1, 4)


def test_setitem_invalid_value():
    A = Matrix([[1, 2], [3, 4]])

    with pytest.raises(ValueError):
        A[0] = [1, float("inf")]


def test_row_sum_out_of_range():
    A = Matrix([[1, 2], [3, 4]])

    with pytest.raises(IndexError):
        A.row_sum(2)


def test_col_sum_out_of_range():
    A = Matrix([[1, 2], [3, 4]])

    with pytest.raises(IndexError):
        A.col_sum(2)