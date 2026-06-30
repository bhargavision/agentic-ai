from langgraph.checkpoint.sqlite import SqliteSaver
from contextlib import ExitStack

DB_PATH="university_memory.db"

_stack=ExitStack()

mem=_stack.enter_context(
    SqliteSaver.from_conn_string(DB_PATH)
)

