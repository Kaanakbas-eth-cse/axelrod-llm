from axelrod import Action, Player

class LLMStrategy(Player):
    """Linear Learning Prisoner's Dilemma strategy"""

    def __init__(self, identifier='LLM'):
        super().__init__(identifier=identifier)

    def strategy(self, opponent):
        """Choose action based on the opponent's past actions"""
        self_history = self.history[-100:]
        opponent_history = opponent.history[-100:]

        # Count the number of cooperative moves made by the opponent
        num_coop_opponent = sum(action == Action.C for action in opponent_history)

        # Calculate the proportion of cooperative moves by the opponent
        prop_coop_opponent = num_coop_opponent / len(opponent_history)

        # Choose to cooperate if the opponent has cooperated more than 60% of the time
        if prop_coop_opponent > 0.6:
            return Action.C

        # Otherwise, choose to defect
        return Action.D
