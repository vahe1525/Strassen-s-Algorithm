class StrassenMultiplier:
    def multiply(self, A, B):
        # Public method to multiply two matrices using Strassen's algorithm
        if not A or not B or len(A) != len(A[0]) or len(B) != len(B[0]) or len(A) != len(B):
            raise ValueError("Strassen's algorithm requires two non-empty square matrices of the same size.")

        return self._strassen(A, B)

    def _strassen(self, A, B):
        n = len(A)

        # Base case: 1x1 matrix
        if n == 1:
            return [[A[0][0] * B[0][0]]]

        # Split matrices into quadrants
        A11, A12, A21, A22 = self._split(A)
        B11, B12, B21, B22 = self._split(B)

        # Compute 7 products
        M1 = self._strassen(self._add(A11, A22), self._add(B11, B22))
        M2 = self._strassen(self._add(A21, A22), B11)
        M3 = self._strassen(A11, self._subtract(B12, B22))
        M4 = self._strassen(A22, self._subtract(B21, B11))
        M5 = self._strassen(self._add(A11, A12), B22)
        M6 = self._strassen(self._subtract(A21, A11), self._add(B11, B12))
        M7 = self._strassen(self._subtract(A12, A22), self._add(B21, B22))

        # Combine results into final quadrants
        C11 = self._add(self._subtract(self._add(M1, M4), M5), M7)
        C12 = self._add(M3, M5)
        C21 = self._add(M2, M4)
        C22 = self._add(self._subtract(self._add(M1, M3), M2), M6)

        # Combine quadrants into final matrix
        return self._combine(C11, C12, C21, C22)

    def _add(self, A, B):
        return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]

    def _subtract(self, A, B):
        return [[A[i][j] - B[i][j] for j in range(len(A[0]))] for i in range(len(A))]

    def _split(self, M):
        n = len(M)
        mid = n // 2
        A11 = [row[:mid] for row in M[:mid]]
        A12 = [row[mid:] for row in M[:mid]]
        A21 = [row[:mid] for row in M[mid:]]
        A22 = [row[mid:] for row in M[mid:]]
        return A11, A12, A21, A22

    def _combine(self, C11, C12, C21, C22):
        top = [c11 + c12 for c11, c12 in zip(C11, C12)]
        bottom = [c21 + c22 for c21, c22 in zip(C21, C22)]
        return top + bottom


A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]

multiplier = StrassenMultiplier()
result = multiplier.multiply(A, B)

print("Result of Strassen's matrix multiplication:")
for row in result:
    print(row)

