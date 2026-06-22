import sqlite3

def get_user_by_id(user_id):
    """VULNERABLE: SQL injection"""
    conn = sqlite3.connect('users.db')
    query = f"SELECT * FROM users WHERE id = {user_id}"  # SQL injection!
    cursor = conn.execute(query)
    return cursor.fetchone()

def get_secret():
    """VULNERABLE: Hardcoded secret"""
    api_key = "sk-123456789abcdefghijklmnop"  # Hardcoded API key!
    return api_key
