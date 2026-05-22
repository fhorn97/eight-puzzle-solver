#
# searcher.py (Final project)
#
# classes for objects that perform state-space search on Eight Puzzles  
#
# name: 
# email:
#
# If you worked with a partner, put his or her contact info below:
# partner's name:
# partner's email:
#

import random
from state import *

class Searcher:
    """ A class for objects that perform random state-space
        search on an Eight Puzzle.
        This will also be used as a superclass of classes for
        other state-space search algorithms.
    """
    ### Add your Searcher method definitions here. ###
    def __init__(self, depth_limit):
        self.states = []
        self.num_tested = 0
        self.depth_limit = depth_limit
    


    def __repr__(self):
        """ returns a string representation of the Searcher object
            referred to by self.
        """
        # You should *NOT* change this method.
        s = type(self).__name__ + ': '
        s += str(len(self.states)) + ' untested, '
        s += str(self.num_tested) + ' tested, '
        if self.depth_limit == -1:
            s += 'no depth limit'
        else:
            s += 'depth limit = ' + str(self.depth_limit)
        return s

    def add_state(self, new_state):
        """ takes a single State obj, new_state, and adds it to the
            searchers list of untested states
            adds a single state to the searcher's list of states
            input: new_state is a single State object
        """
        self.states += [new_state]

    def should_add(self, state):
        """ takes a state obj, state, and returns True if the called Searcher
            should add state to its list of untested states, False otherwise
        """
        # return false if:
            # Searcher has depth limit (other than -1) and state is beyond
            # depth limit

            # state creates a cycle in the search, bc same board already
            # appears in seq of moves that led to state
            # apply creates_cycle() method approp here

            # if neither conditions hold, method should return True
        if self.depth_limit != -1:
            return False
        elif state.creates_cycle() == True:
            return False
        else:
            return True

    def add_states(self, new_states):
        """ takes a list State objects called new_states, and processes the
            elems of new_states one at a time according to specified conditions
            add the states in the list new_states to the searcher's list of states
        """
         # if state s should be added to Searcher's list of untested states
        # (bc s wouldnt cause cycle and isnt beyond searcher's depth limit)
        # the method should use the Searcher's add_state() method to add s to
            # the list of states

        for x in new_states:
            if self.should_add(x):
                self.add_state(x)
       

    def next_state(self):
        """ chooses the next state to be tested from the list of 
            untested states, removing it from the list and returning it
        """
        s = random.choice(self.states)
        self.states.remove(s)
        return s

    def find_solution(self, init_state):
        """ performs full state-space search that begins at specified
            initial state init_state and ends when goal stae is found
            or when the Searcher runs out of untested states
        """

        # searcher should begin by adding init_state to list of states
        self.add_state(init_state)
        while len(self.states) > 0:
            s = self.next_state()
            self.num_tested += 1
            # if searcher finds goal state, it should return it
            if s.is_goal():
                return s
            # if searcher runs out of untested states b4 finding goal state,
            # should return the special keyword None
            else:
                self.add_states(s.generate_successors())
        return None

###### IS THE INCREMENTER FOR NUM_TESTED IN THE RIGHT PLACE


### Add your BFSeacher and DFSearcher class definitions below. ###

class BFSearcher(Searcher):

    def next_state(self):
        """ overrides Searcher class's next_state. Follows FIFO
            choosing the state that's been in list longest.
            It should remove the chosen state from the list of untested states
            should remove the state that has been in list the longest
            
        """
        s = self.states[0]
        self.states.remove(s)
        return s

class DFSearcher(Searcher):
    def next_state(self):
        """ performs a depth-first search following LIFO
            last in first out
        """
        s = self.states[-1]
        self.states.remove(s)
        return s
        
        


def h0(state):
    """ a heuristic function that always returns 0 """
    return 0

### Add your other heuristic functions here. ###


class GreedySearcher(Searcher):
    """ A class for objects that perform an informed greedy state-space
        search on an Eight Puzzle.
    """
    ### Add your GreedySearcher method definitions here. ###


    def __repr__(self):
        """ returns a string representation of the GreedySearcher object
            referred to by self.
        """
        # You should *NOT* change this method.
        s = type(self).__name__ + ': '
        s += str(len(self.states)) + ' untested, '
        s += str(self.num_tested) + ' tested, '
        s += 'heuristic ' + self.heuristic.__name__
        return s

    def __init__(self, heuristic):


### Add your AStarSeacher class definition below. ###

