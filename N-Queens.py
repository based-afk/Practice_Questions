cols=set()
posDiag=set()
negDiag=set()
n=4
result=[]
board=[["."]*n for i in range(0,n)]

def backtrack(r):
    if r==n:
        copy=["".join(row) for row in board]
        result.append(copy)
        return
    for c in range(0,n):
        if c in cols or r-c in negDiag or r+c in posDiag:
            continue
        cols.add(c)
        posDiag.add(r+c)
        negDiag.add(r-c)
        board[r][c]="Q"
        backtrack(r+1)
        cols.remove(c)
        posDiag.remove(r+c)
        negDiag.remove(r-c)
        board[r][c]="."
    return result
backtrack(0)
# print(f"Total Solutions: {len(result)}")
# for i,solution in enumerate(result,1):
#     print(f"\nsolution {i}:")
#     for row in solution:
#         print(row)
if result:
    for row in result[1]:
        print(row)
