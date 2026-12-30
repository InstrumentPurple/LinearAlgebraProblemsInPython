import copy

class Board:
    def __init__(self):
        self.board = []
        self.cell = " "
        self.row = []
        self.rowSize = 35
        self.colSize = 70
        for j in range(0,self.colSize):
            self.row.append(self.cell)
        for i in range(0,self.rowSize):
            self.board.append(copy.deepcopy(self.row))
        self.board[0][0]="."
    def show(self):
        for i in range(0, self.rowSize):
            for j in range(0,self.colSize):
                print(self.board[i][j] + " ", end="")
            print()

    def plotFromOrigin(self, point: list[float]):
        if len(point) != 2:
            return
        row = int(point[1])
        col = int(point[0])

        if row >= len(self.board) or col >= self.colSize:
            return
        
        self.board[row][col] = "#"
