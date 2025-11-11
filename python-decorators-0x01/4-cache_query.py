import time
import sqlite3 
import functools


query_cache = {}

def with_db_connection(func):
    """Decorator that provides a database connection to the function."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        conn = sqlite3.connect('users.db')
        try:
            return func(conn, *args, **kwargs)
        finally:
            conn.close()
    return wrapper

def cache_query(func):
    """Decorator that caches query results based on the SQL query string."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # Extract the query from kwargs or args
        query = None
        if 'query' in kwargs:
            query = kwargs['query']
        elif len(args) > 1:  # conn is first arg, query might be second
            query = args[1]
        
        # If we have a query string, check cache
        if query and query in query_cache:
            print(f"Cache hit for query: {query[:50]}...")
            return query_cache[query]
        
        # Execute the function and cache the result
        result = func(*args, **kwargs)
        
        # Store result in cache if we have a query
        if query:
            query_cache[query] = result
            print(f"Cache miss - stored result for query: {query[:50]}...")
        
        return result
    return wrapper

@with_db_connection
@cache_query
def fetch_users_with_cache(conn, query):
    cursor = conn.cursor()
    cursor.execute(query)
    return cursor.fetchall()

#### First call will cache the result
users = fetch_users_with_cache(query="SELECT * FROM users")

#### Second call will use the cached result
users_again = fetch_users_with_cache(query="SELECT * FROM users")