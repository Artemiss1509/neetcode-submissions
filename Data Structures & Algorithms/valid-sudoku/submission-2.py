class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(len(board)):
            s = set()
            for j in board[i]:
                if j in s:
                    return False
                if j != '.':
                    s.add(j)
        k = 0
        while k < len(board):
            l = 0
            s = set()
            while l < len(board):
                if board[l][k] in s:
                    return False
                if board[l][k] != '.':
                    s.add(board[l][k])
                l+=1
            k+=1
        k = 0
        s, b, d = set(), set(), set()
        while k < len(board):
            l = 0
            if k%3 == 0:
                s, b, d = set(), set(), set()
                
            while l < len(board):
                if l < 3:
                    if board[k][l]!='.' and board[k][l] in s:
                        return False
                    if board[k][l] != '.':
                        s.add(board[k][l])
                elif l > 2 and l < 6:
                    if board[k][l]!='.' and board[k][l] in b:
                        return False
                    if board[k][l] != '.':
                        b.add(board[k][l])
                elif l > 5 and l < 9:
                    if board[k][l]!='.' and board[k][l] in d:
                        return False
                    if board[k][l] != '.':
                        d.add(board[k][l])
                l+=1
            k+=1
                
        return True