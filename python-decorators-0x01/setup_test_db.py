#!/usr/bin/env python3
"""Setup test database for the decorator exercises."""

import sqlite3
import os

def setup_test_database():
    """Create a test database with sample users."""
    # Remove existing database if it exists
    if os.path.exists('users.db'):
        os.remove('users.db')
    
    # Create new database and table
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    
    # Create users table
    cursor.execute('''
        CREATE TABLE users (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            age INTEGER
        )
    ''')
    
    # Insert sample data
    sample_users = [
        (1, 'Alice Johnson', 'alice@example.com', 28),
        (2, 'Bob Smith', 'bob@example.com', 34),
        (3, 'Charlie Brown', 'charlie@example.com', 22),
        (4, 'Diana Prince', 'diana@example.com', 29),
        (5, 'Eve Wilson', 'eve@example.com', 31)
    ]
    
    cursor.executemany(
        'INSERT INTO users (id, name, email, age) VALUES (?, ?, ?, ?)',
        sample_users
    )
    
    conn.commit()
    conn.close()
    
    print("Test database 'users.db' created successfully with sample data.")

if __name__ == "__main__":
    setup_test_database()