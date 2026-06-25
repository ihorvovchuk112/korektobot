from aiogram.fsm.state import State, StatesGroup

class CorrectionProcess(StatesGroup):
    """FSM states for the correction workflow: input, mode selection, and processing."""
    WAITING_FOR_TEXT = State()
    CHOOSING_MODE = State()
    PROCESSING = State()