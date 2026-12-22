"""
Gaussian Elimination Method
----------------------------
Solves a system of n linear equations in n unknowns:
    a11*x1 + a12*x2 + ... + a1n*xn = b1
    a21*x1 + a22*x2 + ... + a2n*xn = b2
    ...
    an1*x1 + an2*x2 + ... + ann*xn = bn

The user enters the size of the system and all coefficients at runtime.
Uses only basic Python constructs: lists, loops, and simple arithmetic.
"""


def get_input_system():
    n = int(input("Enter the number of equations/unknowns (n): "))

    # augmented matrix: each row has n coefficients + 1 right-hand-side value
    matrix = []
    for i in range(n):
        print(f"\nEquation {i + 1}:")
        row = []
        for j in range(n):
            value = float(input(f"  Enter coefficient a[{i+1}][{j+1}]: "))
            row.append(value)
        rhs = float(input(f"  Enter right-hand side b[{i+1}]: "))
        row.append(rhs)
        matrix.append(row)

    return n, matrix


def partial_pivot(matrix, n, step):
    # Find the row (at or below 'step') with the largest absolute value
    # in the current column, to reduce numerical error, then swap it in.
    max_row = step
    max_value = abs(matrix[step][step])

    for i in range(step + 1, n):
        if abs(matrix[i][step]) > max_value:
            max_value = abs(matrix[i][step])
            max_row = i

    if max_row != step:
        matrix[step], matrix[max_row] = matrix[max_row], matrix[step]


def forward_elimination(matrix, n):
    for step in range(n - 1):
        partial_pivot(matrix, n, step)

        pivot = matrix[step][step]
        if pivot == 0:
            print("No unique solution exists (zero pivot encountered).")
            return False

        for i in range(step + 1, n):
            factor = matrix[i][step] / pivot
            for j in range(step, n + 1):
                matrix[i][j] = matrix[i][j] - factor * matrix[step][j]

    return True


def back_substitution(matrix, n):
    x = [0.0] * n

    for i in range(n - 1, -1, -1):
        sum_ax = 0.0
        for j in range(i + 1, n):
            sum_ax += matrix[i][j] * x[j]
        x[i] = (matrix[i][n] - sum_ax) / matrix[i][i]

    return x


def print_matrix(matrix, n):
    for row in matrix:
        formatted = ["{:>10.4f}".format(val) for val in row]
        print(" ".join(formatted))


def main():
    print("=== Gaussian Elimination Method ===\n")
    n, matrix = get_input_system()

    print("\nOriginal augmented matrix:")
    print_matrix(matrix, n)

    success = forward_elimination(matrix, n)
    if not success:
        return

    print("\nUpper triangular (row echelon) matrix after elimination:")
    print_matrix(matrix, n)

    x = back_substitution(matrix, n)

    print("\n=== Solution ===")
    for i in range(n):
        print(f"x{i + 1} = {x[i]:.6f}")


if __name__ == "__main__":
    main()
