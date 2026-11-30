from abc import ABC, abstractmethod

class Piece(ABC):
    def __init__(self, color, position):
        """
        Inicializuje šachovou figurku.
        
        :param color: Barva figurky ('white' nebo 'black').
        :param position: Aktuální pozice na šachovnici jako tuple (row, col).
        """
        
        if color not in ["white", "black"]:
            raise ValueError("Barva musí být 'white' nebo 'black'.")
        if not self.is_position_on_board(position):
            raise ValueError("Pozice musí být na šachovnici (1-8, 1-8).")
        self.__color = color
        self.__position = position

    @abstractmethod
    def possible_moves(self):
        """
        Vrací všechny možné pohyby figurky.
        Musí být implementováno v podtřídách.
        
        :return: Seznam možných pozic [(row, col), ...].
        """
        
        return []

    @staticmethod
    def is_position_on_board(position):
        return 1 <= position[0] <= 8 and 1 <= position[1] <= 8

    @property
    def color(self):
        return self.__color

    @property
    def position(self):
        return self.__position

    @position.setter
    def position(self, new_position):
        if not self.is_position_on_board(new_position):
                    raise ValueError("Pozice musí být na šachovnici (1-8, 1-8).")
        self.__position = new_position

    def __str__(self):
        return f'Piece({self.color}) at position {self.position}'

#пешка
class Pawn(Piece):
    def __init__(self, color, position):
        super().__init__(color, position)
    
    def possible_moves(self):
        final_moves = []

        # if self.color == "white" and self.position[0] == 2:
        #     new_position = (self.position[0] + 2, self.position[1])
        #     if self.is_position_on_board(new_position):
        #         final_moves.append(new_position)
        # if self.color == "black" and self.position[0] == 7:
        #     new_position = (self.position[0] - 2, self.position[1])
        #     if self.is_position_on_board(new_position):
        #         final_moves.append(new_position)

        if self.color == "white":
            new_position = (self.position[0] + 1, self.position[1])
            if self.is_position_on_board(new_position):
                final_moves.append(new_position)
        elif self.color == "black":
            new_position = (self.position[0] - 1, self.position[1])
            if self.is_position_on_board(new_position):
                final_moves.append(new_position)
        return final_moves

    def __str__(self):
        return f'Pawn({self.color}) at position {self.position}'

#конь
class Knight(Piece):
    def possible_moves(self):
        """
        Vrací všechny možné tahy jezdce.
        
        :return: Seznam možných pozic [(row, col), ...].
        """
        row, col = self.position
        moves = [
            (row + 2, col + 1), (row + 2, col - 1),
            (row - 2, col + 1), (row - 2, col - 1),
            (row + 1, col + 2), (row + 1, col - 2),
            (row - 1, col + 2), (row - 1, col - 2)
        ]
        # Filtruje tahy, které jsou mimo šachovnici
        final_moves = []
        for move in moves:
            if self.is_position_on_board(move):
                final_moves.append(move)
        return final_moves

    def __str__(self):
        return f'Knight({self.color}) at position {self.position}'

#слон
class Bishop(Piece):
    def possible_moves(self):
        row, col = self.position
        final_moves = []

        for i in range(1, 8):
            if self.is_position_on_board((row + i, col + i)):
                final_moves.append((row + i, col + i))
            if self.is_position_on_board((row + i, col - i)):
                final_moves.append((row + i, col - i))
            if self.is_position_on_board((row - i, col + i)):
                final_moves.append((row - i, col + i))
            if self.is_position_on_board((row - i, col - i)):
                final_moves.append((row - i, col - i))

        return final_moves
    
    def __str__(self):
            return f'Bishop({self.color}) at position {self.position}'

#ладья
class Rook(Piece):
    def possible_moves(self):
        row, col = self.position
        final_moves = []

        for i in range(1, 9):
            if i != row:
                final_moves.append((i, col))
            if i != col:
                final_moves.append((row, i))

        return final_moves
    def __str__(self):
            return f'Rook({self.color}) at position {self.position}'

#ферзь
class Queen(Piece):
    def possible_moves(self):
        rook_moves = Rook(self.color, self.position).possible_moves()
        bishop_moves = Bishop(self.color, self.position).possible_moves()
        return rook_moves + bishop_moves
    def __str__(self):
            return f'Queen({self.color}) at position {self.position}'

#король
class King(Piece):
    def possible_moves(self):
        row, col = self.position
        final_moves = []

        for i in range(-1, 2):
            for j in range(-1, 2):
                if i == 0 and j == 0:
                    continue
                new_position = (row + i, col + j)
                if self.is_position_on_board(new_position):
                    final_moves.append(new_position)

        return final_moves
    def __str__(self):
            return f'King({self.color}) at position {self.position}'
    
if __name__ == "__main__":
    piece = Knight("black", (1, 2))
    print(piece)
    print(piece.possible_moves())
    # piece = Pawn("white", (1, 1))
    # print(piece)
    # print(piece.possible_moves())
    # pieces = [
    #     Pawn("white", (1, 1)),
    #     Pawn("black", (8, 8)),
    #     Knight("white", (1, 1)),
    #     Bishop("black", (4, 4)),
    #     Rook("white", (4, 4)),
    #     Queen("black", (4, 4)),
    #     King("white", (1, 1))
    # ]

    # for piece in pieces:
    #     print(piece)
    #     print(piece.possible_moves())
    #     print()
    # pawn = Pawn("white", (2, 1))

    # pawn.position = (3, 1)
    # print(pawn.position)

    # pawn.position = (9, 1)
