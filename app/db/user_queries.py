

def create_user(db, email, password_hash):
    cursor = db.cursor();
    cursor.execute("""
    INSERT INTO users (email, password_hash) 
    VALUES (%s, %s) 
    RETURNING id
    """, (email, password_hash))                          
    user_id = cursor.fetchone()[0]
    db.commit()
    cursor.close()
    return user_id

def get_user(db, email):
    cursor = db.cursor()
    cursor.execute("""
        SELECT id,email,password_hash 
        FROM users 
        WHERE email = %s
        """,
        (email,)
    )
    user = cursor.fetchone()
    cursor.close()
    return user