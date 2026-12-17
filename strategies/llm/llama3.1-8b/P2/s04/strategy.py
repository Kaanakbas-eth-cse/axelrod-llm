import axelrod
import random

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        my_history = self.history[1:]  # skip first action, which is always C
        opponent_history = opponent.history[:-1]
        
        # look for a defector who cooperated in the previous round
        opponent_defector = next((i for i in range(len(opponent_history)-1) 
                                 if opponent_history[i] == axelrod.Action.C and opponent_history[i+1] == axelrod.Action.D), 
                                 None)
        
        if opponent_defector is not None and opponent_defector > len(my_history):
            return axelrod.Action.D
        
        # if we've been cooperating and the other player has been defecting
        if all(action == axelrod.Action.C for action in my_history) and any(action == axelrod.Action.D for action in opponent_history):
            return axelrod.Action.D
        
        # if the opponent has defected and we have not, defect
        if any(action == axelrod.Action.D for action in opponent_history) and not any(action == axelrod.Action.D for action in my_history):
            return axelrod.Action.D
        
        # otherwise, cooperate
        return axelrod.Action.C
