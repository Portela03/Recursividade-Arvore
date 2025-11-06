def solve_n_queens(n):
    solutions = []
    cols = set()
    diag1 = set()
    diag2 = set()
    board = [-1] * n

    def backtrack(row):
        if row == n:
            sol = []
            for r in range(n):
                row_s = ['.'] * n
                row_s[board[r]] = 'Q'
                sol.append(''.join(row_s))
            solutions.append(sol)
            return
        for c in range(n):
            if c in cols or (row - c) in diag1 or (row + c) in diag2:
                continue
            cols.add(c); diag1.add(row - c); diag2.add(row + c)
            board[row] = c
            backtrack(row + 1)
            cols.remove(c); diag1.remove(row - c); diag2.remove(row + c)
            board[row] = -1

    backtrack(0)
    return solutions


if __name__ == '__main__':
    sols = solve_n_queens(8)
    print('Found', len(sols), 'solutions for 8-queens')
    print(sols[0])
