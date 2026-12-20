import axelrod as ax

class LLMStrategy(ax.Player):
    def strategy(self, opponent):
        # if there is a pattern, exploit it
        self.patterns = self.get_patterns()
        for p, f in self.patterns:
            if f:
                self.exploit_pattern(p)
                return ax.Action.D

        # or if we are in the beginning of the tournament
        if len(self.history) < 10:
            self.beginning = True
            return ax.Action.C

        # try to cooperate with the opponent who cooperates the most
        cooperates_most = max(opponent.history.count(ax.Action.C), len(opponent.history))
        if cooperates_most > len(opponent.history) // 2:
            return ax.Action.C

        # if no pattern is detected, cooperate
        return ax.Action.C

    def get_patterns(self):
        self.patterns = []
        for i in range(len(self.history)):
            pattern = self.history[:i]
            for j in range(i + 1, len(self.history)):
                if self.history[i:j] == pattern:
                    self.patterns.append((pattern, self.history[j:].count(ax.Action.D) > len(self.history) // 2))
                    break
        return self.patterns

    def exploit_pattern(self, pattern):
        self.beginning = False
        self.pattern = pattern

    def cooperate_with_most_cooperative(self, opponent):
        cooperates_most = max(opponent.history.count(ax.Action.C), len(opponent.history))
        if cooperates_most > len(opponent.history) // 2:
            return ax.Action.C
        return ax.Action.D
