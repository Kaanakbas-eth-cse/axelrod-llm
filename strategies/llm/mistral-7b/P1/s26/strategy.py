from axelrod import Player, Action
import math
import random
import copy

class LLMStrategy(Player):
    def __init__(self, id, name='LLM Strategy'):
        super().__init__(id, name)
        self.memory = {}

    def strategy(self, opponent):
        if self.number_of_rounds < 200:
            history = (copy.deepcopy(self.history), copy.deepcopy(opponent.history))
            if history not in self.memory:
                self.memory[history] = self.guess_optimal_move(history)
            return self.memory[history]
        else:
            return self.memory_strategy(opponent)

    def memory_strategy(self, opponent):
        history = (copy.deepcopy(self.history), copy.deepcopy(opponent.history))
        if history in self.memory:
            return self.memory[history]
        else:
            return self.choose_best_response()

    def guess_optimal_move(self, history):
        if len(history) < 200:
            return 'C'
        else:
            self.memory[history] = self.choose_best_response()
            return self.memory[history]

    def choose_best_response(self):
        freq_table = self.frequency_table()
        best_response = max(freq_table, key=freq_table.get)
        if best_response[-1] > freq_table['C'] and best_response != 'D':
            return best_response
        else:
            return 'C'

    def frequency_table(self):
        freq_table = {}
        for action in ['C', 'D']:
            freq_table[action] = self.count_actions(action)
        return freq_table

    def count_actions(self, action):
        count = 0
        for move in self.history:
            if move == action:
                count += 1
        return count
