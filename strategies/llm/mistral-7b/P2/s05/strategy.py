from axelrod import Action, Player

class LLMStrategy(Player):
    name = "LLMStrategy"
    version = "1.0"

    def strategy(self, opponent):
        history_self = self.history
        history_opponent = opponent.history

        def get_last_actions(history):
            return history[-200:][::-1]  # Get the last 200 actions from the history and reverse the order

        latest_action_self = get_last_actions(history_self)[-1]
        latest_action_opponent = get_last_actions(history_opponent)[-1]

        if latest_action_self == latest_action_opponent == Action.C:
            return Action.C  # Cooperate if both players have been cooperating

        if latest_action_self == Action.C and latest_action_opponent == Action.D:
            return Action.D  # Defect if the opponent has recently defected

        return Action.C  # Cooperate by default, with a tendency to switch to defect if the opponent defects frequently
