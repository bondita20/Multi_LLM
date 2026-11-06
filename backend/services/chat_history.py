import sqlite3
import uuid
from pathlib import Path


DB_PATH = (
    Path(__file__).resolve().parents[1]
    / "database"
    / "chat_history.db"
)

# Create the database directory automatically
DB_PATH.parent.mkdir(parents=True, exist_ok=True)


def get_connection():
    """Connect to the existing chat history database."""
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def create_conversation(
    title: str,
    conversation_type: str = "gemini",
) -> str:
    """Create a conversation and return its ID."""
    conversation_id = str(uuid.uuid4())

    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO conversations (
                conversation_id,
                title,
                conversation_type
            )
            VALUES (?, ?, ?)
            """,
            (conversation_id, title[:50], conversation_type),
        )

    return conversation_id


def get_conversation(conversation_id: str):
    """Return conversation details, or None if not found."""
    with get_connection() as conn:
        row = conn.execute(
            """
            SELECT conversation_id, title, created_at,
                   conversation_type
            FROM conversations
            WHERE conversation_id = ?
            """,
            (conversation_id,),
        ).fetchone()

    return dict(row) if row else None


def get_history(
    conversation_id: str,
    model: str,
) -> list[dict[str, str]]:
    """Retrieve messages for one model in a conversation."""
    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT role, content
            FROM messages
            WHERE conversation_id = ?
              AND model = ?
            ORDER BY message_id ASC
            """,
            (conversation_id, model),
        ).fetchall()

    return [
        {"role": row["role"], "content": row["content"]}
        for row in rows
    ]


def save_message(
    conversation_id: str,
    model: str,
    role: str,
    content: str,
) -> None:
    """Save one user or assistant message."""
    if role not in ("user", "assistant"):
        raise ValueError("Role must be 'user' or 'assistant'.")

    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO messages (
                conversation_id,
                model,
                role,
                content
            )
            VALUES (?, ?, ?, ?)
            """,
            (conversation_id, model, role, content),
        )



def initialize_database():
    """Create chat history tables if they do not exist."""

    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS conversations (
                conversation_id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                conversation_type TEXT NOT NULL
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                message_id INTEGER PRIMARY KEY AUTOINCREMENT,
                conversation_id TEXT NOT NULL,
                model TEXT NOT NULL,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (conversation_id)
                    REFERENCES conversations(conversation_id)
                    ON DELETE CASCADE
            )
        """)

        conn.execute("""
            CREATE INDEX IF NOT EXISTS idx_messages_conversation_model
            ON messages(conversation_id, model)
        """)


initialize_database()






