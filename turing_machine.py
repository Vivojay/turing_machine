# Deps
import time
# import numpy as np
from typing_extensions import Optional, Any
from utils import BLANK, RIGHT, LEFT
# TODO: Define `demo_programs` = ...

class TapeCell:
    def __init__(
        self,
        value: Optional[str] = BLANK
    ):
        self.value = value
        self.left = None
        self.right = None

class TuringMachine:
    def __init__(
        self,
        input_string: str,
        start_state: str,
        accepting_states: tuple[str, ...] = ('q_accept',),
        rejecting_states: tuple[str, ...] = ('q_reject',),
        rules: Optional[dict[tuple[str, Any], tuple[str, Any, str]]] = None
    ):
        self.input_string = input_string
        self.current_state = start_state
        self.accepting_states = accepting_states
        self.rejecting_states = rejecting_states
        self.language = None
        self.head_cell = None
        self.tape_start_ptr = None
        self.rules = rules if rules is not None else {}
        self.steps_taken = 0

    def prepare(self):
        # simple cases (early returns)
        if self.input_string is None:
            raise ValueError("input_string cannot be None")

        if self.input_string == '':
            self.head_cell = TapeCell(BLANK)
            self.tape_start_ptr = self.head_cell
            self.language = set()
            return

        if len(self.input_string) == 1:
            print(f'single-char self.input_string: {self.input_string}')
            self.head_cell = TapeCell(self.input_string)
            self.tape_start_ptr = self.head_cell
            self.language = set(self.input_string)
            return

        print(f'multichar self.input_string: {self.input_string}')
        # main preparation of tape
        self.head_cell = TapeCell(self.input_string[0])
        self.tape_start_ptr = self.head_cell
        cell = self.head_cell # pointer to starting TapeCell
        for i in self.input_string[1:]:
            new_cell = TapeCell(i)
            cell.right = new_cell
            cell.right.left = cell
            cell = cell.right
        # Language
        self.language = set(self.input_string) # freeze the language set, no OutOfLang will be allowed afterwards

    def take_step(self):
        if self.current_state in self.rejecting_states:
            return 1 # halt machine (reject)
        if self.current_state in self.accepting_states:
            return 0 # halt machine (accept)
        if self.rules == {}:
            return 1 # halt machine (reject)
        next_info = self.rules[(self.current_state, self.head_cell.value)]
        new_state, new_head_value, new_direction = next_info
        new_direction = new_direction.strip().lower()
        if new_direction not in ('left', 'right'):
            raise ValueError(f"`direction` in transition rules must be either 'left' or 'right'. Received invalid direction: {new_direction} for rule {(self.current_state, self.head_cell.value)}")

        self.current_state, self.head_cell.value = new_state, new_head_value
        if new_direction == LEFT:
            if self.head_cell.left is None:
                new_blank_cell = TapeCell(BLANK)
                self.head_cell.left = new_blank_cell
                self.tape_start_ptr = new_blank_cell
                self.head_cell.left.right = self.head_cell
            self.head_cell = self.head_cell.left
        else:
            if self.head_cell.right is None:
                new_blank_cell  = TapeCell(BLANK)
                self.head_cell.right = new_blank_cell
                self.head_cell.right.left = self.head_cell
            self.head_cell = self.head_cell.right

        # self.current_state, self.head_cell.value = new_state, new_head_value
        self.steps_taken += 1

    def take_steps(self, step_count: int = 1):
        if not isinstance(step_count, int):
            raise ValueError('`step_count` must be a positive (non-zero) integer')
        step_count = max(step_count, 0) # handles negative `step_count` values
        if step_count == 0:
            raise ValueError('`step_count` must be a positive (non-zero) integer')
        for _ in range(step_count):
            self.take_step()

    def run(self, verbose: bool = False, delay_ms: Optional[float] = 1000.0):
        while True:
            result = self.take_step()
            if result is not None:
                if verbose: print(['accepted', 'rejected'][result])
                return result

            if verbose:
                print(f'step {self.steps_taken}: ', end='')
                self.read_tape()

            if delay_ms is not None:
                time.sleep(delay_ms / 1000)

    def read_tape(self):
        cell = self.tape_start_ptr # pointer to starting TapeCell
        while cell is not None:
            print(cell.value, end = ' -> ')
            cell = cell.right
        print('None')

