import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        my_history = self.history[1:]  # Exclude the first round
        opponent_history = opponent.history[1:]  # Exclude the first round
        if len(my_history) == 0:  # If this is the first round
            return ax.Action.C  # Cooperate for the first round

        # Calculate the average payoff of mutual cooperation
        mutual_cooperation_payoffs = []
        for i in range(len(my_history) - 1):
            if my_history[i] == ax.Action.C and my_history[i + 1] == ax.Action.C:
                mutual_cooperation_payoffs.append(3)
            elif my_history[i] == ax.Action.D and my_history[i + 1] == ax.Action.D:
                mutual_cooperation_payoffs.append(1)
        if len(mutual_cooperation_payoffs) > 0:
            avg_mutual_cooperation_payoff = sum(mutual_cooperation_payoffs) / len(mutual_cooperation_payoffs)
        else:
            avg_mutual_cooperation_payoff = 0

        # Choose the action based on the average payoff of mutual cooperation
        if avg_mutual_cooperation_payoff >= 2:
            return ax.Action.C
        elif self._random.random() < 0.7:  # Cooperate with 70% probability
            return ax.Action.C
        else:  # Defect with 30% probability
            return ax.Action.D
