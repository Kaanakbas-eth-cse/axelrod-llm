import axelrod

class LLMStrategy(axelrod.Player):
    def strategy(self, opponent):
        # If it's the first move, always cooperate
        if not self.history:
            return axelrod.Action.C
        
        # Otherwise, mimic the opponent's last move
        last_opponent_move = opponent.history[-1]
        
        # Introduce a small probability of random choice to avoid strict copying
        if self._random.random() < 0.05:
            return self._random.choice([axelrod.Action.C, axelrod.Action.D])
        
        return last_opponent_move
