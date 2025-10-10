from typing import Dict, Set, Tuple


class DFA:

    def __init__(self, rules_file: str):
        self.start_state: str = ""
        self.final_states: Set[str] = set()
        self.transitions: Dict[Tuple[str, str], str] = {}
        self._load_rules(rules_file)

    def _load_rules(self, filepath: str) -> None:
        with open(filepath, 'r') as file:
            for line in file:
                line = line.strip()
                if not line or line.startswith('#'):
                    continue

                if line.startswith('Start_state'):
                    self.start_state = line.split('=')[1].strip()
                elif line.startswith('Final_state'):
                    states_str = line.split('=')[1].strip()
                    self.final_states = {
                        s.strip()
                        for s in states_str.split(',')
                    }
                else:
                    parts = line.split()
                    if len(parts) >= 3:
                        current_state = parts[0]
                        input_char = parts[1]
                        next_state = parts[2]
                        self.transitions[(current_state,
                                          input_char)] = next_state

    def get_next_state(self, current_state: str,
                       char: str) -> Tuple[bool, str]:
        next_state = self.transitions.get((current_state, char))
        if next_state:
            return True, next_state
        return False, current_state

    def is_final_state(self, state: str) -> bool:
        return state in self.final_states
