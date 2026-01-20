from aiogram.fsm.state import State, StatesGroup


class UserStates(StatesGroup):
    waiting_proof_task_id = State()


class WithdrawStates(StatesGroup):
    choosing_bank = State()
    entering_requisites = State()
    confirming = State()


class AdminAddTaskStates(StatesGroup):
    choosing_type = State()
    entering_title = State()
    entering_description = State()
    entering_reward = State()
    entering_comment_text = State()
