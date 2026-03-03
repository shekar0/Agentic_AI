import requests
import trafilatura
from database.db import get_connection


# Save URL source
def save_url_source(url: str):
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        return "Failed to fetch URL"

    content = trafilatura.extract(response.text)

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT OR IGNORE INTO saved_sources (url, content) VALUES (?, ?)",
        (url, content)
    )

    conn.commit()
    conn.close()

    return "URL saved successfully"


# Get all saved sources
def get_saved_sources():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT url, saved_at FROM saved_sources ORDER BY id DESC"
    )

    rows = cursor.fetchall()
    conn.close()
    return rows


# Get content by URL
def get_source_content_by_url(url: str):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT content FROM saved_sources WHERE url = ?",
        (url,)
    )

    row = cursor.fetchone()
    conn.close()

    return row[0] if row else None