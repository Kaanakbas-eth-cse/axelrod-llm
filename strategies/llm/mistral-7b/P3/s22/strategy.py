from axelrod import Action, Player
import random, math

class LLMStrategy(Player):
    def strategy(self, opponent):
        self.actions = [Action.C, Action.D]
        self.strategy_name = "LLM"

        history = self.history + opponent.history
        flipped_history = []
        for action in history:
            if random.random() < 0.05:
                action = Action.flip(action)
            flipped_history.append(action)

        score_matrix = [[0, 0, 0, 0],
                         [0, 3, 0, 1],
                         [0, 0, 1, 5],
                         [0, 5, 0, 1]]

        if self.history and self.history[-1] == opponent.history[-1]:
            response = self.actions[0]  # cooperate if opponent has cooperated more than defected
        elif len(history) > 100 and sum([score_matrix[i][self.actions.index(history[-1])] for i in range(4)]) > sum([score_matrix[i][self.actions.index(opponent.history[-1])] for i in range(4)]):
            response = self.actions[0]  # cooperate if my average score > opponent's average score in the last 100 moves
        else:
            response = self.actions[random.randint(0, 1)]  # defect or cooperate randomly

        for action in flipped_history:
            if action == response:
                response = Action.flip(response)  # flip the action if it was flipped during the game

        return response
