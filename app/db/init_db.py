from app.db.database import get_connection

def init_db():
    conn = get_connection()
    
    cursor = conn.cursor()
    
    # Users
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id SERIAL PRIMARY KEY,
        email VARCHAR(255) UNIQUE NOT NULL,
        password_hash VARCHAR(255) NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)
    
    # Sessions
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sessions(
        session_id UUID PRIMARY KEY,
        user_id INTEGER REFERENCES users(id),
        resume TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP  
    )""")
    
    # Messages 
    cursor.execute("""
    CREATE TABLE  IF NOT EXISTS messages(
        id SERIAL PRIMARY KEY,
        session_id UUID REFERENCES sessions(id),
        role VARCHAR(20) NOT NULL,
        content TEXT NOT NULL  
    )""")
    
    conn.commit()
    
    cursor.close()
    conn.close()