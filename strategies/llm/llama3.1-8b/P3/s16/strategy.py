import axelrod as ax
import random

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        # Get past actions
        my_history = self.history[-100:]
        opp_history = opponent.history[-100:]

        # Calculate average payoff of cooperation and defection
        coop_payoff = 0
        for i in range(len(my_history) - 1):
            if my_history[i] == ax.Action.C and opp_history[i] == ax.Action.C:
                coop_payoff += 3
            elif my_history[i] == ax.Action.C and opp_history[i] == ax.Action.D:
                coop_payoff -= 5
            elif my_history[i] == ax.Action.D and opp_history[i] == ax.Action.C:
                coop_payoff += 5
            elif my_history[i] == ax.Action.D and opp_history[i] == ax.Action.D:
                coop_payoff += 1
        coop_payoff /= len(my_history) - 1

        def_payoff = 0
        for i in range(len(my_history) - 1):
            if my_history[i] == ax.Action.D and opp_history[i] == ax.Action.C:
                def_payoff += 5
            elif my_history[i] == ax.Action.D and opp_history[i] == ax.Action.D:
                def_payoff += 1
        def_payoff /= len(my_history) - 1

        # Flip with small probability
        if self._random.random() < 0.05:
            return ax.Action.C if my_history[-1] == ax.Action.D else ax.Action.D

        # Choose action with higher expected payoff
        if coop_payoff > def_payoff:
            return ax.Action.C
        else:
            return ax.Action.D
