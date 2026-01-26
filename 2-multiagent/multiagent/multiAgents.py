# multiAgents.py
# --------------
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


from util import manhattanDistance
from game import Directions
import random, util

from game import Agent
from pacman import GameState

class ReflexAgent(Agent):
    """
    A reflex agent chooses an action at each choice point by examining
    its alternatives via a state evaluation function.

    The code below is provided as a guide.  You are welcome to change
    it in any way you see fit, so long as you don't touch our method
    headers.
    """


    def getAction(self, gameState: GameState):
        """
        You do not need to change this method, but you're welcome to.

        getAction chooses among the best options according to the evaluation function.

        Just like in the previous project, getAction takes a GameState and returns
        some Directions.X for some X in the set {NORTH, SOUTH, WEST, EAST, STOP}
        """
        # Collect legal moves and successor states
        legalMoves = gameState.getLegalActions()

        # Choose one of the best actions
        scores = [self.evaluationFunction(gameState, action) for action in legalMoves]
        bestScore = max(scores)
        bestIndices = [index for index in range(len(scores)) if scores[index] == bestScore]
        chosenIndex = random.choice(bestIndices) # Pick randomly among the best

        "Add more of your code here if you want to"

        return legalMoves[chosenIndex]

    def evaluationFunction(self, currentGameState: GameState, action):
        """
        Design a better evaluation function here.

        The evaluation function takes in the current and proposed successor
        GameStates (pacman.py) and returns a number, where higher numbers are better.

        The code below extracts some useful information from the state, like the
        remaining food (newFood) and Pacman position after moving (newPos).
        newScaredTimes holds the number of moves that each ghost will remain
        scared because of Pacman having eaten a power pellet.

        Print out these variables to see what you're getting, then combine them
        to create a masterful evaluation function.
        """
        # Useful information you can extract from a GameState (pacman.py)
        successorGameState = currentGameState.generatePacmanSuccessor(action)
        newPos = successorGameState.getPacmanPosition()
        newFood = successorGameState.getFood()
        newGhostStates = successorGameState.getGhostStates()
        newScaredTimes = [ghostState.scaredTimer for ghostState in newGhostStates]
        
        score = successorGameState.getScore()
        foodList = newFood.asList()

        minFoodDistance = min(manhattanDistance(newPos, food) for food in foodList) if foodList else 0
        ghostDistances = [manhattanDistance(newPos, ghost.getPosition()) for ghost in newGhostStates]  
        minGhostDistance = min(ghostDistances)
             
        #Immediate danger from ghost
        if minGhostDistance <= 2 and sum(newScaredTimes) == 0.0:
            return -float('inf')
        
        if minFoodDistance > 0:
            score += 1.0 / (minFoodDistance)  #Closer food is better
        


        #First select food by distance from ghosts
        #After that select food by distance from pacman
        #for food in foodList:
        #    oldFoodDistance = manhattanDistance(currentGameState.getPacmanPosition(), food) #Distance from pacman to food
        #    foodDistance = manhattanDistance(newPos, food)

            #Aggregate ghost distances to food, select food with highest average distance
            #ghostDistancesToFood = [manhattanDistance(food, ghost.getPosition()) for ghost in newGhostStates]
            #minGhostDistanceToFood = min(ghostDistancesToFood)
            
            #Score food based on distance to ghosts and distance to Pacman
            #foodScore = (minGhostDistanceToFood * 2) - foodDistance
            #foodScore = -foodDistance  #Closer food is better
            #foodScores.append((foodScore, foodDistance))


        # Select the food with the highest score
        #bestFoodScore = min(foodScores)[0]
        #bestFoodDistance = min(foodScores)[1]

        #Update score based on best food
        #if foodDistance > oldFoodDistance:
        #    score += bestFoodScore

        #Combine distances into score
        #score += 1.0 / (minFoodDistance + 1)  #Closer food is better

        if minGhostDistance < 3:
            score -= 2.0 / (minGhostDistance)  #Closer ghost is worse

        
        return score

def scoreEvaluationFunction(currentGameState: GameState):
    """
    This default evaluation function just returns the score of the state.
    The score is the same one displayed in the Pacman GUI.

    This evaluation function is meant for use with adversarial search agents
    (not reflex agents).
    """
    return currentGameState.getScore()

class MultiAgentSearchAgent(Agent):
    """
    This class provides some common elements to all of your
    multi-agent searchers.  Any methods defined here will be available
    to the MinimaxPacmanAgent, AlphaBetaPacmanAgent & ExpectimaxPacmanAgent.

    You *do not* need to make any changes here, but you can if you want to
    add functionality to all your adversarial search agents.  Please do not
    remove anything, however.

    Note: this is an abstract class: one that should not be instantiated.  It's
    only partially specified, and designed to be extended.  Agent (game.py)
    is another abstract class.
    """

    def __init__(self, evalFn = 'scoreEvaluationFunction', depth = '2'):
        self.index = 0 # Pacman is always agent index 0
        self.evaluationFunction = util.lookup(evalFn, globals())
        self.depth = int(depth)

class MinimaxAgent(MultiAgentSearchAgent):
    """
    Your minimax agent (question 2)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the minimax action from the current gameState using self.depth
        and self.evaluationFunction.

        Here are some method calls that might be useful when implementing minimax.

        gameState.getLegalActions(agentIndex):
        Returns a list of legal actions for an agent
        agentIndex=0 means Pacman, ghosts are >= 1

        gameState.generateSuccessor(agentIndex, action):
        Returns the successor game state after an agent takes an action

        gameState.getNumAgents():
        Returns the total number of agents in the game

        gameState.isWin():
        Returns whether or not the game state is a winning state

        gameState.isLose():
        Returns whether or not the game state is a losing state
        """

        def minimax(state, agentIndex, currentDepth):
            # If we've wrapped past the last agent, start a new ply
            if agentIndex >= state.getNumAgents():
                agentIndex = 0
                currentDepth += 1

            #Terminal state: If we've reached the search depth (measured in Pacman moves), or if the state is a win/loss
            if currentDepth > self.depth or state.isWin() or state.isLose():
                return self.evaluationFunction(state)

            #Pacman (max agent)
            if agentIndex == 0:
                bestValue = -float('inf')
                for action in state.getLegalActions(0):
                    succ = state.generateSuccessor(0, action)
                    val = minimax(succ, 1, currentDepth)
                    bestValue = max(bestValue, val)
                return bestValue
            #Ghosts (min agents)
            else:
                bestValue = float('inf')
                for action in state.getLegalActions(agentIndex):
                    succ = state.generateSuccessor(agentIndex, action)
                    val = minimax(succ, agentIndex + 1, currentDepth)
                    bestValue = min(bestValue, val)
                return bestValue

        #Choose best action for Pacman. After Pacman takes an action we've
        #completed one Pacman depth, so start minimax with agentIndex=1 and currentDepth=1 (unless no ghosts).
        bestAction = None
        bestValue = -float('inf')
        numAgents = gameState.getNumAgents()
        pacmanActions = gameState.getLegalActions(0)
        for action in pacmanActions:
            succ = gameState.generateSuccessor(0, action)
            if numAgents == 1:
                # No ghosts: next agent is Pacman again, and we've completed one depth
                val = minimax(succ, 0, 1)
            else:
                val = minimax(succ, 1, 1)
            if val > bestValue or bestAction is None:
                bestValue = val
                bestAction = action

        return bestAction
        

class AlphaBetaAgent(MultiAgentSearchAgent):

    """
    Your minimax agent with alpha-beta pruning (question 3)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the minimax action using self.depth and self.evaluationFunction
        """
        # Implement alpha-beta with the same depth semantics as minimax above.
        def minimaxAB(state, agentIndex, currentDepth, alpha, beta):
            # If we've wrapped past the last agent, start a new ply
            numAgents = state.getNumAgents()
            if agentIndex >= numAgents:
                agentIndex = 0
                currentDepth += 1

            #Terminal state: If we've reached the search depth (measured in Pacman moves), or if the state is a win/loss
            if currentDepth > self.depth or state.isWin() or state.isLose():
                return self.evaluationFunction(state)

            # Pacman (max agent)
            if agentIndex == 0:
                v = -float('inf')
                actions = state.getLegalActions(0)
                for action in actions:
                    succ = state.generateSuccessor(0, action)
                    val = minimaxAB(succ, 1, currentDepth, alpha, beta)
                    if val > v:
                        v = val
                    # Beta cutoff
                    if v > beta:
                        return v
                    alpha = max(alpha, v)
                return v

            # Ghosts (min agent)
            else:
                v = float('inf')
                actions = state.getLegalActions(agentIndex)
                for action in actions:
                    succ = state.generateSuccessor(agentIndex, action)
                    val = minimaxAB(succ, agentIndex + 1, currentDepth, alpha, beta)
                    if val < v:
                        v = val
                    # Alpha cutoff
                    if v < alpha:
                        return v
                    beta = min(beta, v)
                return v

        bestAction = None
        bestValue = -float('inf')
        alpha = -float('inf')
        beta = float('inf')
        numAgents = gameState.getNumAgents()
        pacmanActions = gameState.getLegalActions(0)
        for action in pacmanActions:
            succ = gameState.generateSuccessor(0, action)
            if numAgents == 1:
                val = minimaxAB(succ, 0, 1, alpha, beta)
            else:
                val = minimaxAB(succ, 1, 1, alpha, beta)
            if val > bestValue or bestAction is None:
                bestValue = val
                bestAction = action
            # Update alpha for pruning across siblings
            alpha = max(alpha, bestValue)

        return bestAction


class ExpectimaxAgent(MultiAgentSearchAgent):
    """
      Your expectimax agent (question 4)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the expectimax action using self.depth and self.evaluationFunction

        All ghosts should be modeled as choosing uniformly at random from their
        legal moves.
        """
        # Implement expectimax with same depth semantics (depth counts Pacman moves)
        def expectimax(state, agentIndex, currentDepth):
            # Wrap and increment depth when we pass last agent
            numAgents = state.getNumAgents()
            if agentIndex >= numAgents:
                agentIndex = 0
                currentDepth += 1

            # Terminal or depth reached
            if state.isWin() or state.isLose() or currentDepth > self.depth:
                return self.evaluationFunction(state)

            # Pacman (max agent)
            if agentIndex == 0:
                best = -float('inf')
                actions = state.getLegalActions(0)
                if not actions:
                    return self.evaluationFunction(state)
                for action in actions:
                    succ = state.generateSuccessor(0, action)
                    val = expectimax(succ, 1, currentDepth)
                    if val > best:
                        best = val
                return best

            else:
                actions = state.getLegalActions(agentIndex)
                if not actions:
                    return self.evaluationFunction(state)
                total = 0.0
                for action in actions:
                    succ = state.generateSuccessor(agentIndex, action)
                    val = expectimax(succ, agentIndex + 1, currentDepth)
                    total += val
                return total / len(actions) #EV = sum/number of actions

        bestAction = None
        bestValue = -float('inf')
        numAgents = gameState.getNumAgents()
        for action in gameState.getLegalActions(0):
            succ = gameState.generateSuccessor(0, action)
            if numAgents == 1:
                val = expectimax(succ, 0, 1)
            else:
                val = expectimax(succ, 1, 1)
            if val > bestValue or bestAction is None:
                bestValue = val
                bestAction = action
        return bestAction

def betterEvaluationFunction(currentGameState: GameState):
    """
    Your extreme ghost-hunting, pellet-nabbing, food-gobbling, unstoppable
    evaluation function (question 5).

    DESCRIPTION: <write something here so we know what you did>

    In the initial evaluation function, the score of a certain move was primarily based the proximity of ghosts.
    Pacman was incentivized to move away from ghosts if any were immediately nearby, and to move to closest food otherwise.

    Now, Pacman is incentivized to move towards food, but the score is weighted by the distance of the food to the nearest ghost.
    This means that Pacman will prioritize food that is further away from ghosts, even if it is slightly further away from Pacman.
    This should help Pacman avoid getting trapped by ghosts while still making progress towards eating all the food.
    Pacman is also incentivized to eat scared ghosts if they are within a reasonable distance.

    """
    actions = currentGameState.getLegalActions(0)

    # Evaluate all possible successor states and pick the best score
    scores = []
    for action in actions:
        successorGameState = currentGameState.generatePacmanSuccessor(action)
        newPos = successorGameState.getPacmanPosition()
        newFood = successorGameState.getFood()
        newGhostStates = successorGameState.getGhostStates()
        newScaredTimes = [ghostState.scaredTimer for ghostState in newGhostStates]
            
        score = successorGameState.getScore()
        foodList = newFood.asList()

        minFoodDistance = min(manhattanDistance(newPos, food) for food in foodList) if foodList else 0
        ghostDistances = [manhattanDistance(newPos, ghost.getPosition()) for ghost in newGhostStates]  
        minGhostDistance = min(ghostDistances)

        #Eat ghost if scared and close
        if minGhostDistance <= 4 and sum(newScaredTimes) > 0.0:
            score += 20.0 / (minGhostDistance)

        #Immediate danger from ghost
        if minGhostDistance <= 2 and sum(newScaredTimes) == 0.0:
            score = -float('inf')
            
        if minFoodDistance > 0 and minGhostDistance > 0:
            score += 1.0 / (minFoodDistance)
            score += 1.0 / (minFoodDistance * minGhostDistance)
        scores.append(score)
    return max(scores) if scores else currentGameState.getScore()
        

# Abbreviation
better = betterEvaluationFunction
