from aiogram.dispatcher.filters.state import State, StatesGroup

# Create your states here.

class PresentationCreation(StatesGroup):
    topic = State()
    description = State()
    slide_count = State()