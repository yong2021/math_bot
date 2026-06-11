import sqlite3
import os
from typing import List, Tuple, Dict


def get_vscode_state_db_path() -> str:
    """Get the path to VS Code global state database."""
    return os.path.expanduser(r"~\AppData\Roaming\Code\User\globalStorage\state.vscdb")


def list_all_keys() -> List[str]:
    """
    List all key items from VS Code global state database.
    
    Returns:
        List of all keys sorted alphabetically
        
    Raises:
        FileNotFoundError: If database file does not exist
        sqlite3.Error: If database query fails
    """
    db_path = get_vscode_state_db_path()
    
    if not os.path.exists(db_path):
        raise FileNotFoundError(f"Database file not found at: {db_path}")
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    try:
        cursor.execute("SELECT key FROM ItemTable ORDER BY key")
        keys = [row[0] for row in cursor.fetchall()]
        return keys
    finally:
        conn.close()


def get_key_value(key: str) -> str:
    """
    Get the value for a specific key from VS Code global state database.
    
    Args:
        key: The key to look up
        
    Returns:
        The value associated with the key, or None if key doesn't exist
        
    Raises:
        FileNotFoundError: If database file does not exist
        sqlite3.Error: If database query fails
    """
    db_path = get_vscode_state_db_path()
    
    if not os.path.exists(db_path):
        raise FileNotFoundError(f"Database file not found at: {db_path}")
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    try:
        cursor.execute("SELECT value FROM ItemTable WHERE key = ?", (key,))
        result = cursor.fetchone()
        return result[0] if result else None
    finally:
        conn.close()


def get_all_items() -> Dict[str, str]:
    """
    Get all key-value pairs from VS Code global state database.
    
    Returns:
        Dictionary of all keys and their values
        
    Raises:
        FileNotFoundError: If database file does not exist
        sqlite3.Error: If database query fails
    """
    db_path = get_vscode_state_db_path()
    
    if not os.path.exists(db_path):
        raise FileNotFoundError(f"Database file not found at: {db_path}")
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    try:
        cursor.execute("SELECT key, value FROM ItemTable ORDER BY key")
        items = {row[0]: row[1] for row in cursor.fetchall()}
        return items
    finally:
        conn.close()


def print_all_keys_formatted() -> None:
    """
    Print all keys from VS Code global state database in a formatted list.
    """
    try:
        keys = list_all_keys()
        print(f"Total key items: {len(keys)}\n")
        print("All keys:")
        print("-" * 80)
        
        for i, key in enumerate(keys, 1):
            print(f"{i:3d}. {key}")
            
    except FileNotFoundError as e:
        print(f"Error: {e}")
    except sqlite3.Error as e:
        print(f"Database error: {e}")


def search_keys(pattern: str) -> List[str]:
    """
    Search for keys matching a pattern (case-insensitive).
    
    Args:
        pattern: Search pattern (substring match)
        
    Returns:
        List of matching keys
        
    Raises:
        FileNotFoundError: If database file does not exist
        sqlite3.Error: If database query fails
    """
    db_path = get_vscode_state_db_path()
    
    if not os.path.exists(db_path):
        raise FileNotFoundError(f"Database file not found at: {db_path}")
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    try:
        cursor.execute(
            "SELECT key FROM ItemTable WHERE key LIKE ? ORDER BY key",
            (f"%{pattern}%",)
        )
        matches = [row[0] for row in cursor.fetchall()]
        return matches
    finally:
        conn.close()


if __name__ == "__main__":
    #print_all_keys_formatted()
    search_pattern = "secret"
    matches = search_keys(search_pattern)
    print(f"Keys containing '{search_pattern}':")
    for key in matches:
        print(f"  - {key}")