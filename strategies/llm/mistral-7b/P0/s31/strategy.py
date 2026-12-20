from axelrod import Player, Action
import math, random, itertools

class LLMStrategy(Player):
    name = "LLMStrategyCorrected"

    def strategy(self, opponent):
        """A simple LLM strategy that adjusts its strategy based on the opponent's score."""

        def update_scores(player, opponent):
            player_scores = {'C': 0, 'D': 0}
            opponent_scores = {'C': 0, 'D': 0}

            for history in [player.history, opponent.history]:
                for action in history:
                    player_scores[action] += math.ceil(len(history) / 2)
                    opponent_scores[action] += math.floor(len(history) / 2)

            return player_scores, opponent_scores

        player_scores, opponent_scores = update_scores(self, opponent)
        opponent_score = opponent_scores['C'] + opponent_scores['D']
        self_score = self.score['C'] + self.score['D']

        if opponent_score > self_score:
            return Action.D
        elif self_score > opponent_score:
            return Action.C
        else:
            return Action.C if self._random.random() > 0.5 else Action.D
