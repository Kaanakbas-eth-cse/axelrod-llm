import axelrod as axl

class LLMStrategy(axl.Player):
    name = 'LLMStrategy'
    classifier = {
        'memory_depth': float('inf'),  # The number of rounds the player remembers
        'stochastic': False,
        'makes_use_of': set(),
        'long_run_time': False,
        'inspects_source': False,
        'manipulates_source': False,
        'manipulates_state': False,
    }

    def strategy(self, opponent: axl.Player) -> axl.Action:
        # Check if it's the first round
        if not self.history:
            return axl.Action.C  # Always cooperate on the first move

        # Calculate the frequency of the opponent's last action
        last_opponent_action = opponent.history[-1]
        if len(opponent.history) > 1:
            previous_opponent_action = opponent.history[-2]
            last_opponent_action_frequency = (opponent.history.count(previous_opponent_action) + 
                                             (last_opponent_action == previous_opponent_action)) / (len(opponent.history) - 1)
        else:
            last_opponent_action_frequency = 1.0

        # Decide to defect with a certain probability based on the opponent's last action frequency
        if self._random.random() < last_opponent_action_frequency * 0.6:
            return axl.Action.D  # Defect with a higher probability if the opponent cooperated recently
        else:
            return axl.Action.C  # Otherwise, cooperate
