#
# board.py (Final project)
#
# A Board class for the Eight Puzzle
#
# name: Frazier Horn
# email: fhorn@bu.edu   
#
# If you worked with a partner, put his or her contact info below:
# partner's name: Ekin Kurak
# partner's email: ebkurak@bu.edu
#

class Board:
    """ A class for objects that represent an Eight Puzzle board.
    """
    def __init__(self, digitstr):
        """ a constructor for a Board object whose configuration
            is specified by the input digitstr
            input: digitstr is a permutation of the digits 0-9
        """
        # check that digitstr is 9-character string
        # containing all digits from 0-9
        assert(len(digitstr) == 9)
        for x in range(9):
            assert(str(x) in digitstr)

        self.tiles = [[0] * 3 for x in range(3)]
        self.blank_r = -1
        self.blank_c = -1

        # Put your code for the rest of __init__ below.
        # Do *NOT* remove our code above.

        height = len(self.tiles)
        width = len(self.tiles[0])
        x = 0

        for r in range(height):
            for c in range(width):
                if int(digitstr[x]) == 0:
                    self.blank_r = r
                    self.blank_c = c
                self.tiles[r][c] = int(digitstr[x])
                x += 1
        
    ### Add your other method definitions below. ###
    def __repr__(self):
        """ returns a string representation of a Board object
        """
        # each tile should be repr by single-char str, followed by a space
        # blank cell should be repr by underscore char followed by space
        # should be a newline char '\n' after char's for each row

        s = ''
        for r in range(len(self.tiles)):
            for c in range(len(self.tiles[0])):
                if self.tiles[r][c] == 0:
                    s += '_ '
                else:
                    s += str(self.tiles[r][c]) + ' '
            s += '\n'
        return s

    # method 3
    def move_blank(self, direction):
        """ takes a string direction that specifies direction
            blank should move, and attempts to modify the contents
            of the called Board object accordingly
            input: direction is a string
        """
        # determine the new row and col coordinates of the blank cell
        # ..based on the value of direction.
        # first, store these new coord's in temp loc var's, NOT attributes themselves
        temp_blankr = 0
        temp_blankc = 0
        r = self.blank_r
        c = self.blank_c
        if direction == 'up':
            temp_blankr = self.blank_r - 1
            temp_blankc = self.blank_c
            if temp_blankr > 2 or temp_blankr < 0:
                return False
            else:
                self.tiles[r][c] = self.tiles[r-1][c]
                self.blank_r = temp_blankr
                self.blank_c = temp_blankc
                self.tiles[r-1][c] = 0
                return True
        elif direction == 'down':
            temp_blankr = self.blank_r + 1
            temp_blankc = self.blank_c
            if temp_blankr > 2 or temp_blankr < 0:
                return False
            else:
                self.tiles[r][c] = self.tiles[r+1][c]
                self.blank_r = temp_blankr
                self.blank_c = temp_blankc
                self.tiles[r+1][c] = 0
                return True
        elif direction == 'left':
            temp_blankr = self.blank_r 
            temp_blankc = self.blank_c - 1
            if temp_blankc > 2 or temp_blankc < 0:
                return False
            else:
                self.tiles[r][c] = self.tiles[r][c-1]
                self.blank_r = temp_blankr
                self.blank_c = temp_blankc
                self.tiles[r][c-1] = 0
                return True
        elif direction == 'right':
            temp_blankr = self.blank_r 
            temp_blankc = self.blank_c + 1
            if temp_blankc > 2 or temp_blankc < 0:
                return False
            else:
                self.tiles[r][c] = self.tiles[r][c+1]
                self.blank_r = temp_blankr
                self.blank_c = temp_blankc
                self.tiles[r][c+1] = 0
                return True
        else:
            print("unknown direction:", direction)
            print(False)

    # method 4
    def digit_string(self):
        """ returns the string of digits that was used when creating
            the board
        """
        s = ''
        for r in range(len(self.tiles)):
            for c in range(len(self.tiles[0])):
                s += str(self.tiles[r][c])
        return s

    # method 5
    def copy(self):
        new_board = Board(self.digit_string())
        return new_board

    # method 6
    def num_misplaced(self):
        """ returns the number of tiles in the called Board obj that
            are not where they should be in the goal state
        """
        # do NOT include the blank cell in this count
        # ..even if its not where it should be in goal state
        counter = 0
        misplaced = 0
        for r in range(len(self.tiles)):
            for c in range(len(self.tiles[0])):
                if self.tiles[r][c] == 0:
                    misplaced += 0
                elif self.tiles[r][c] != counter:
                    misplaced += 1
                counter += 1
        return misplaced

    # method 7
    def __eq__(self, other):
        """ overloads the == operator creating a version of the operator
            that works for Board objects
        """
        if self.tiles == other.tiles:
            return True
        else:
            return False

        

        

        
    
                    
            
