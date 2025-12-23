"""
Database migration script to add image_url column to existing cars table
"""

import sqlite3

def migrate_database():
    conn = sqlite3.connect('car_showroom.db')
    cursor = conn.cursor()
    
    try:
        # Check if column already exists
        cursor.execute("PRAGMA table_info(cars)")
        columns = [column[1] for column in cursor.fetchall()]
        
        if 'image_url' not in columns:
            print("Adding image_url column to cars table...")
            cursor.execute('ALTER TABLE cars ADD COLUMN image_url TEXT')
            conn.commit()
            print("✓ Successfully added image_url column!")
        else:
            print("✓ image_url column already exists")
        
    except Exception as e:
        print(f"✗ Error: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    migrate_database()
