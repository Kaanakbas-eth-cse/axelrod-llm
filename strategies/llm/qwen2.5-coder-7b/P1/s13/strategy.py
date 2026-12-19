import axelrod as axl

class LLMStrategy(axl.Player):
    name = 'Tit-for-Tat with Random Errors'
    classifier = {
        'memory_depth': 1,
        'stochastic': True,
        'makes_use_of': set(),
        'long_run_time': False,
        'compete_hlandsman': True,
        'manipulates_opponent': False
    }

    def strategy(self, opponent: axl.Player) -> axl.Action:
        if not self.history:
            return axl.Action.C  # Cooperate on the first move
        # Mirror the opponent's last move with a small probability of random defection
        if self._random.random() < 0.01:  # 1% chance of random defection
            return axl.Action.D
        return opponent.history[-1]
