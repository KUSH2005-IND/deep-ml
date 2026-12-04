def matrix_determinant_and_trace(matrix: list[list[float]]) -> tuple[float, float]:
    """
    Compute the determinant and trace of a square matrix.
    
    Args:
        matrix: A square matrix (n x n) represented as list of lists
    
    Returns:
        Tuple of (determinant, trace)
    """
    # Your code here

    n = len(matrix)
    det = 0
    trace = 0

    if n == 1:
        det = matrix[0][0]

    elif n == 2:
        det = matrix[0][0]*matrix[1][1] - matrix[0][1]*matrix[1][0]

    else:
        for j in range(n):
            minor = []

            for row in matrix[1:]:
                minor.append(row[:j] + row[j+1:])

            det += (-1)**j * matrix[0][j] * matrix_determinant_and_trace(minor)[0]

    for i in range(n):
        trace += matrix[i][i]

    return float(det), float(trace)


