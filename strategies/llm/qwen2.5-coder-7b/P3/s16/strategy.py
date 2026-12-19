import axelrod as axl

class LLMStrategy(axl.Player):
    def strategy(self, opponent: axl.Player) -> axl.Action:
        if not opponent.history:
            return axl.Action.C  # Start by cooperating
        if self._random.random() < 0.05:  # 5% chance to defect randomly
            return axl.Action.D
        return opponent.history[-1]  # Mirror the opponent's last action
