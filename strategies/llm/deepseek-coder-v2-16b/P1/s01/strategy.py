import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # Initialize a dictionary to store the total scores for each possible action
        scores = { 'C': 0, 'D': 0 }
        
        # If this is the first round, cooperate
        if not self.history or not opponent.history:
            return axelrod.Action.C
        
        # Calculate the total scores for each action based on the history
        for i in range(len(self.history)):
            if self.history[i] == 'C' and opponent.history[i] == 'C':
                scores['C'] += 3
                scores['D'] += 3
            elif self.history[i] == 'C' and opponent.history[i] == 'D':
                scores['C'] += 0
                scores['D'] += 5
            elif self.history[i] == 'D' and opponent.history[i] == 'C':
                scores['C'] += 5
                scores['D'] += 0
            elif self.history[i] == 'D' and opponent.history[i] == 'D':
                scores['C'] += 1
                scores['D'] += 1
        
        # Choose the action with the higher total score
        if scores['C'] >= scores['D']:
            return axelrod.Action.C
        else:
            return axelrod.Action.D
