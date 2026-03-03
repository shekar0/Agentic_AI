from typing import Any
from database.db import get_connection


# Save conversation
def save_conversation(query: str, response: Any):
    conn = get_connection()
    cursor = conn.cursor()

    # Convert complex objects (e.g. CrewOutput) to a string for storage
    response_str = response if isinstance(response, (str, bytes)) else str(response)

    cursor.execute(
        "INSERT INTO conversations (user_query, agent_response) VALUES (?, ?)",
        (query, response_str)
    )

    conn.commit()
    conn.close()


# Retrieve conversation history
def get_conversation_history(limit: int = 10):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT user_query, agent_response, timestamp FROM conversations ORDER BY id DESC LIMIT ?",
        (limit,)
    )

    rows = cursor.fetchall()
    conn.close()
    return rows


# Save generated report
def save_report(query: str, report: Any):
    conn = get_connection()
    cursor = conn.cursor()

    report_str = report if isinstance(report, (str, bytes)) else str(report)

    cursor.execute(
        "INSERT INTO reports (query, report_content) VALUES (?, ?)",
        (query, report_str)
    )

    conn.commit()
    conn.close()