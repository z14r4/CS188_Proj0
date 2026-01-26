# search.py
# ---------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
# 
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).


"""
In search.py, you will implement generic search algorithms which are called by
Pacman agents (in searchAgents.py).
"""

import util

class SearchProblem:
    """
    This class outlines the structure of a search problem, but doesn't implement
    any of the methods (in object-oriented terminology: an abstract class).

    You do not need to change anything in this class, ever.
    """

    def getStartState(self):
        """
        Returns the start state for the search problem.
        """
        util.raiseNotDefined()

    def isGoalState(self, state):
        """
          state: Search state

        Returns True if and only if the state is a valid goal state.
        """
        util.raiseNotDefined()

    def getSuccessors(self, state):
        """
          state: Search state

        For a given state, this should return a list of triples, (successor,
        action, stepCost), where 'successor' is a successor to the current
        state, 'action' is the action required to get there, and 'stepCost' is
        the incremental cost of expanding to that successor.
        """
        util.raiseNotDefined()

    def getCostOfActions(self, actions):
        """
         actions: A list of actions to take

        This method returns the total cost of a particular sequence of actions.
        The sequence must be composed of legal moves.
        """
        util.raiseNotDefined()


def tinyMazeSearch(problem):
    """
    Returns a sequence of moves that solves tinyMaze.  For any other maze, the
    sequence of moves will be incorrect, so only use this for tinyMaze.
    """
    from game import Directions
    s = Directions.SOUTH
    w = Directions.WEST
    return  [s, s, w, s, w, w, s, w]

def depthFirstSearch(problem: SearchProblem):
    """
    Search the deepest nodes in the search tree first.
    """
    visited = set()
    stack = util.Stack()
    start = problem.getStartState()
    stack.push((start, []))  # (state, path)
    while not stack.isEmpty():
        current_state, path = stack.pop()
        if current_state not in visited:
            visited.add(current_state)
            if problem.isGoalState(current_state):
                return path
            for successor, action, _ in problem.getSuccessors(current_state):
                if successor not in visited:
                    stack.push((successor, path + [action]))
    util.raiseNotDefined()


    # visited = []
    # stack = util.Stack()
    # start = problem.getStartState()

    # #successors = problem.getSuccessors(start)
    # stack.push((start, []))  # (state, path)
    # #for successor in successors:
    #     #stack.push((successor[0], [successor[1]]))  # (state, path)
    #     #visited.append(successor[0])
    # while not stack.isEmpty():
    #     current_state, path = stack.pop()

    #     print("Current State: ", current_state)
    #     print("Path: ", path)
    #     print("Stack: ", stack.list)
    #     print("Visited: ", visited)

    #     if problem.isGoalState(current_state):
    #         return path
    #     successors = problem.getSuccessors(current_state)
    #     for successor in successors:
    #         if successor[0] not in visited:
    #             visited.append(successor[0])
    #             stack.push((successor[0], path + [successor[1]]))
    # util.raiseNotDefined()
    
    # visited = []
    # stack = util.Stack()
    # order= []

    # start = problem.getStartState()
    # stack.push((start, []))  # (state, path)
    # while stack:
    #     current_node, order = stack.pop()

    #     if problem.isGoalState(current_node):
    #          return order
    #     print("order: "+ order)
    #     if current_node not in visited:
    #         visited.append(current_node) #Mark as visited
    #         order.append(current_node) #Add to Order
    #         #Add unvisited neighbors to stack in reverse order
    #         for successor in problem.getSuccessors(current_node):
    #             if successor not in visited:
    #                 stack.push((successor[0], (order + [successor[1]])))
    # util.raiseNotDefined()            
    # visited = []  # to keep track of visited nodes
    # stack = util.Stack()
    # start = problem.getStartState()
    # stack.push((start, []))  # (state, path)
    # while not stack.isEmpty():
    #     current_state, path = stack.pop()
    #     if problem.isGoalState(current_state):
    #         return path
    #     successors = problem.getSuccessors(current_state)
    #     print("Current State:", current_state, "successors: ", successors)
    #     for successor in successors:
    #         if successor[0] not in visited:
    #             stack.push((successor[0], path + [successor[1]]))
    
    # util.raiseNotDefined()
    # visited = []  # to keep track of visited nodes
    # stack = util.Stack()
    # start = problem.getStartState()
    # stack.push((start, []))  # (state, path)
    # while not stack.isEmpty():
    #     current_state, path = stack.pop()
    #     print("Current State:", current_state, "successor: ", successor)
    #     if current_state not in visited:
    #         visited.append(current_state)
    #         if problem.isGoalState(current_state):
    #             return path
    #         successors = problem.getSuccessors(current_state)
    #         for successor in successors:
    #             if successor[0] not in visited:
    #                 stack.push((successor[0], path + [successor[1]]))





def breadthFirstSearch(problem: SearchProblem):
    """Search the shallowest nodes in the search tree first."""
    visited = set()
    queue = util.Queue()
    start = problem.getStartState()
    queue.push((start, []))  # (state, path)

    while not queue.isEmpty():
        current_state, path = queue.pop()
        if current_state not in visited:
            visited.add(current_state)
            if problem.isGoalState(current_state):
                return path
            for successor, action, _ in problem.getSuccessors(current_state):
                if successor not in visited:
                    queue.push((successor, path + [action]))
    #util.raiseNotDefined()

# visited = set()
#     queue = deque([start])
#     visited.add(start)

#     while queue:
#         vertex = queue.popleft()
#         print(vertex)  # Process the node
#         for neighbor in graph[vertex]:
#             if neighbor not in visited:
#                 visited.add(neighbor)
#                 queue.append(neighbor)
#     return visited

def uniformCostSearch(problem: SearchProblem):
    """Search the node of least total cost first."""
    visited = set()
    queue = util.PriorityQueueWithFunction(lambda x: problem.getCostOfActions(x[1]))
    start = problem.getStartState()
    queue.push((start, []))  # (state, path)
    while not queue.isEmpty():
        current_state, path = queue.pop()
        if current_state not in visited:
            visited.add(current_state)
            if problem.isGoalState(current_state):
                return path
            for successor, action, _ in problem.getSuccessors(current_state):
                if successor not in visited:
                    queue.push((successor, path + [action]))
    util.raiseNotDefined()

    # while not queue.isEmpty():
    #     current_state, path = queue.pop()
    #     if current_state not in visited:
    #         visited.add(current_state)
    #         if problem.isGoalState(current_state):
    #             return path
    #         #Select the successor with the lowest cost
    #         #min(successor[_] for successor in problem.getSuccessors(current_state))
    #         for successor, action, _ in sorted(problem.getSuccessors(current_state), key=lambda x: x[2]):
    #             print("Successor: ", successor, "Action: ", action, "Cost: ", _)
    #             if successor not in visited:
    #                 queue.push((successor, path + [action]))
    # util.raiseNotDefined()


def nullHeuristic(state, problem=None):
    """
    A heuristic function estimates the cost from the current state to the nearest
    goal in the provided SearchProblem.  This heuristic is trivial.
    """
    return 0

def aStarSearch(problem: SearchProblem, heuristic=nullHeuristic):
    """Search the node that has the lowest combined cost and heuristic first."""
    visited = set()
    queue = util.PriorityQueueWithFunction(lambda x: problem.getCostOfActions(x[1]) + heuristic(x[0], problem))
    start = problem.getStartState()
    queue.push((start, []))  # (state, path)
    while not queue.isEmpty():
        current_state, path = queue.pop()
        if current_state not in visited:
            visited.add(current_state)
            if problem.isGoalState(current_state):
                return path
            for successor, action, _ in problem.getSuccessors(current_state):
                if successor not in visited:
                    queue.push((successor, path + [action]))
    util.raiseNotDefined()

### Pseudocode 
# function A*-GRAPH-SEARCH(problem, frontier) return a solution or failure
#     reached ← an empty dict mapping nodes to the cost to each one
#     frontier ← INSERT((MAKE-NODE(INITIAL-STATE[problem]),0), frontier)
#     while not IS-EMPTY(frontier) do
#         node, node.CostToNode ← POP(frontier)
#         if problem.IS-GOAL(node.STATE) then return node
#         if node.STATE is not in reached or reached[node.STATE] > node.CostToNode then
#             reached[node.STATE] = node.CostToNode
#             for each child-node in EXPAND(problem, node) do
#                 frontier ← INSERT((child-node, child-node.COST + CostToNode), frontier)
#     return failure





# Abbreviations
bfs = breadthFirstSearch
dfs = depthFirstSearch
astar = aStarSearch
ucs = uniformCostSearch
