import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG

def create_connection():
    """Create a database connection"""      
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        return connection
    except Error as e:
        # We'll handle the error in the main app
        print(f"Database connection error: {e}")
        return None

def init_database():
    """Initialize the database with required tables"""
    connection = create_connection()
    if connection:
        try:
            cursor = connection.cursor()
            
            # Create users table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    email VARCHAR(255) UNIQUE NOT NULL,
                    name VARCHAR(255) NOT NULL,
                    password VARCHAR(255) NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Create moods table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS moods (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    user_email VARCHAR(255) NOT NULL,
                    mood VARCHAR(50) NOT NULL,
                    notes TEXT,
                    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_email) REFERENCES users(email) ON DELETE CASCADE
                )
            """)
            
            connection.commit()
            cursor.close()
            connection.close()
            return True
        except Error as e:
            print(f"Error initializing database: {e}")
            return False
    return False

def create_account(email, name, password):
    """Create a new user account"""
    connection = create_connection()
    if connection:
        try:
            cursor = connection.cursor()
            cursor.execute(
                "INSERT INTO users (email, name, password) VALUES (%s, %s, %s)",
                (email, name, password)
            )
            connection.commit()
            cursor.close()
            connection.close()
            return True
        except Error as e:
            print(f"Error creating account: {e}")
            return False
    return False

def authenticate_user(email, password):
    """Authenticate user login"""
    connection = create_connection()
    if connection:
        try:
            cursor = connection.cursor(dictionary=True)
            cursor.execute(
                "SELECT name, password FROM users WHERE email = %s", 
                (email,)
            )
            user = cursor.fetchone()
            cursor.close()
            connection.close()
            
            if user and user['password'] == password:
                return user['name']
            return None
        except Error as e:
            print(f"Error during authentication: {e}")
            return None
    return None

def save_mood(user_email, mood, notes):
    """Save a mood entry to database"""
    connection = create_connection()
    if connection:
        try:
            cursor = connection.cursor()
            cursor.execute(
                "INSERT INTO moods (user_email, mood, notes) VALUES (%s, %s, %s)",
                (user_email, mood, notes)
            )
            connection.commit()
            cursor.close()
            connection.close()
            return True
        except Error as e:
            print(f"Error saving mood: {e}")
            return False
    return False

def get_all_moods_with_ids(user_email):
    """Get all moods with their database IDs for a user"""
    connection = create_connection()
    if connection:
        try:
            cursor = connection.cursor(dictionary=True)
            cursor.execute(
                "SELECT id, mood, notes, timestamp FROM moods WHERE user_email = %s ORDER BY timestamp DESC",
                (user_email,)
            )
            moods = cursor.fetchall()
            cursor.close()
            connection.close()
            return moods
        except Error as e:
            print(f"Error loading moods: {e}")
            return []
    return []

def get_mood_by_id(mood_id):
    """Get a specific mood entry by ID"""
    connection = create_connection()
    if connection:
        try:
            cursor = connection.cursor(dictionary=True)
            cursor.execute("SELECT * FROM moods WHERE id = %s", (mood_id,))
            mood = cursor.fetchone()
            cursor.close()
            connection.close()
            return mood
        except Error as e:
            print(f"Error getting mood: {e}")
            return None
    return None

def update_mood(mood_id, mood, notes):
    """Update an existing mood entry"""
    connection = create_connection()
    if connection:
        try:
            cursor = connection.cursor()
            cursor.execute(
                "UPDATE moods SET mood = %s, notes = %s WHERE id = %s",
                (mood, notes, mood_id)
            )
            connection.commit()
            cursor.close()
            connection.close()
            return True
        except Error as e:
            print(f"Error updating mood: {e}")
            return False
    return False

def delete_mood(mood_id):
    """Delete a mood entry"""
    connection = create_connection()
    if connection:
        try:
            cursor = connection.cursor()
            cursor.execute("DELETE FROM moods WHERE id = %s", (mood_id,))
            connection.commit()
            cursor.close()
            connection.close()
            return True
        except Error as e:
            print(f"Error deleting mood: {e}")
            return False
    return False