from typing import Dict, Set, Tuple


class DFA:

    def __init__(self, rules_file: str):
        self.start_state: str = ""
        self.final_states: Set[str] = set()
        self.dead_state: str = "State_TRAP"  # dead/trap state
        self.transitions: Dict[Tuple[str, str], str] = {}
        self.wildcard_transitions: Dict[str, str] = {
        }  # state -> next_state for * (any char).
        self.token_types: Dict[str, str] = {}
        self.keywords: Set[str] = set()
        self._load_rules(rules_file)

    def _load_rules(self, filepath: str) -> None:
        with open(filepath, "r", encoding="utf-8") as file:
            for raw in file:
                line = raw.strip()
                if not line or line.startswith("#"):
                    continue

                if line.startswith("Start_state"):
                    self.start_state = line.split("=")[1].strip()
                elif line.startswith("Dead_state"):
                    self.dead_state = line.split("=")[1].strip()
                elif line.startswith("Final_state"):
                    states_str = line.split("=")[1].strip()
                    self.final_states = {
                        s.strip()
                        for s in states_str.split(",")
                    }
                elif line.startswith("TokenType_"):
                    parts = line.split("=")
                    state_name = parts[0].replace("TokenType_", "").strip()
                    token_type = parts[1].strip()
                    self.token_types[state_name] = token_type
                elif line.startswith("Keyword_"):
                    parts = line.split("=")
                    keyword = parts[0].replace("Keyword_", "").strip().lower()
                    token_type = parts[1].strip()
                    self.keywords.add(keyword)
                    self.token_types[f"Keyword_{keyword}"] = token_type
                else:
                    parts = line.split()
                    if len(parts) >= 3:
                        current_state = parts[0]
                        input_char = parts[1]
                        next_state = parts[2]

                        # check if wildcard transition
                        if input_char == '<ANY>':
                            self.wildcard_transitions[
                                current_state] = next_state
                        else:  # normal specific character transition
                            self.transitions[(current_state,
                                              input_char)] = next_state

    def get_next_state(self, current: str, ch: str) -> tuple[bool, str]:
        if current == self.dead_state:
            return True, self.dead_state

        nxt = self.transitions.get((current, ch))
        if nxt:
            return True, nxt

        if current in self.wildcard_transitions:
            return True, self.wildcard_transitions[current]

        # no valid transition -> dead state
        return True, self.dead_state

    def is_final_state(self, state: str) -> bool:
        return state in self.final_states

    def is_dead_state(self, state: str) -> bool:
        return state == self.dead_state

    def get_token_type(self, state: str, lexeme: str) -> str:
        if lexeme.lower() in self.keywords:
            return self.token_types.get(f"Keyword_{lexeme.lower()}", "KEYWORD")

        # unknown token type
        return self.token_types.get(state, "UNKNOWN")