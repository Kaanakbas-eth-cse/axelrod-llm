import axelrod

class LLMStrategy(axelrod.Player):
    name = "LLMStrategy"

    def strategy(self, opponent):
        if not self.history:
            # Cooperate initially
            return axelrod.Action.C

        # Calculate the proportion of times the opponent has cooperated
        cooperation_rate = opponent.history.count(axelrod.Action.C) / len(opponent.history)
        
        # Use a threshold to decide the action
        if cooperation_rate > 0.6:
            # Cooperate if opponent has cooperated more than 60% of the time
            return axelrod.Action.C
        elif cooperation_rate < 0.4:
            # Defect if opponent has cooperated less than 40% of the time
            return axelrod.Action.D
        else:
            # Randomly choose between cooperate and defect with equal probability
            return axelrod.Action.C if self._random.random() < 0.5 else axelrod.Action.D
