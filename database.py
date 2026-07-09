import sqlite3
DATABASE_NAME= "trekking.db"

def get_connection():
    connection = sqlite3.connect(DATABASE_NAME) #Creating Database if it does'nt exist
    connection.row_factory=sqlite3.Row # Default tuple, but .Row returns Dictionary
    connection.execute("PRAGMA foreign_keys = ON")
    return connection

def initialize_database():
    connection = get_connection()
    curr = connection.cursor()


    #Creating users table
    curr.execute("""
            CREATE TABLE IF NOT EXISTS users(
                 id INTEGER PRIMARY KEY AUTOINCREMENT,
                 name TEXT NOT NULL,
                 email TEXT UNIQUE NOT NULL,
                 password TEXT NOT NULL,
                 role TEXT NOT NULL
                 CHECK(role IN('admin','staff','user')),
                 approved INTEGER DEFAULT 0,
                 blacklisted INTEGER DEFAULT 0
                 )
                 """)
    

    #Creating treks table
    curr.execute("""
            CREATE TABLE IF NOT EXISTS treks(
                 id INTEGER PRIMARY KEY AUTOINCREMENT,
                 name TEXT NOT NULL,
                 location TEXT NOT NULL,
                 difficulty TEXT NOT NULL
                 CHECK (difficulty IN ('Easy','Moderate','Hard')),
                 duration INTEGER NOT NULL,
                 available_slots INTEGER NOT NULL,
                 assigned_staff_id INTEGER,
                 status TEXT NOT NULL
                 CHECK (status IN ('Pending Staff','Pending Acceptance','Assigned','Started','Completed')),
                 start_date TEXT NOT NULL,
                 end_date TEXT NOT NULL,
                 FOREIGN KEY (assigned_staff_id) REFERENCES users(id) 
                 )
                 """)
    

    #Creating bookings table
    curr.execute("""
            CREATE TABLE IF NOT EXISTS bookings(
                 id INTEGER PRIMARY KEY AUTOINCREMENT,
                 user_id INTEGER NOT NULL,
                 trek_id INTEGER NOT NULL,
                 booking_date TEXT NOT NULL,
                 status TEXT NOT NULL
                 CHECK(status IN ('Booked', 'Cancelled', 'Completed')),
                 FOREIGN KEY (user_id) REFERENCES users(id),
                 FOREIGN KEY (trek_id) REFERENCES treks(id)
                 )
                 """)
    
    connection.commit()
    connection.close()




def create_default_admin():

    connection = get_connection()
    curr=connection.cursor()

    curr.execute("""
            SELECT id 
                 FROM users
                 WHERE role ='admin'            
    """)
    admin = curr.fetchone()

    if admin is None:
        curr.execute("""
                INSERT INTO users
                     (name,email,password,role,approved)
                     VALUES (?,?,?,?,?)
                     """, (
                         "Administrator",
                         "admin@gotrek.com",
                         "admin@123",
                         "admin",
                         1
                     ))
        connection.commit()
    
    connection.close()




def get_admin_dashboard_data():

    connection = get_connection()
    curr = connection.cursor()

    curr.execute("SELECT COUNT(*) FROM treks")
    total_treks = curr.fetchone()[0]

    curr.execute("SELECT COUNT(*) FROM users WHERE role='user'")
    total_users = curr.fetchone()[0]

    curr.execute("SELECT COUNT(*) FROM users WHERE role='staff'")
    total_staff = curr.fetchone()[0]

    curr.execute("SELECT COUNT(*) FROM bookings")
    total_bookings = curr.fetchone()[0]

    connection.close()

    return {
        "total_treks": total_treks,
        "total_users": total_users,
        "total_staff": total_staff,
        "total_bookings": total_bookings
    }



def insert_trek(
    name,
    location,
    difficulty,
    duration,
    available_slots,
    start_date,
    end_date
):

    connection = get_connection()
    curr = connection.cursor()

    curr.execute("""
        INSERT INTO treks
        (
            name,
            location,
            difficulty,
            duration,
            available_slots,
            status,
            start_date,
            end_date
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        name,
        location,
        difficulty,
        duration,
        available_slots,
        "Pending Staff",
        start_date,
        end_date
    ))

    connection.commit()
    connection.close()




def get_all_treks():

    connection = get_connection()
    curr = connection.cursor()

    curr.execute("""
        SELECT *
        FROM treks
        ORDER BY start_date
    """)

    treks = curr.fetchall()
    connection.close()

    return treks



def get_trek_by_id(trek_id):

    connection = get_connection()
    curr = connection.cursor()

    curr.execute("""
        SELECT *
        FROM treks
        WHERE id = ?
    """, (trek_id,))
    trek = curr.fetchone()

    connection.close()

    return trek



def update_trek(
    trek_id,
    name,
    location,
    difficulty,
    duration,
    available_slots,
    start_date,
    end_date
):

    connection = get_connection()
    curr = connection.cursor()

    curr.execute("""
        UPDATE treks
        SET
            name = ?,
            location = ?,
            difficulty = ?,
            duration = ?,
            available_slots = ?,
            start_date = ?,
            end_date = ?
        WHERE id = ?
    """, (
        name,
        location,
        difficulty,
        duration,
        available_slots,
        start_date,
        end_date,
        trek_id
    ))

    connection.commit()
    connection.close()


def delete_trek(trek_id):

    connection = get_connection()
    curr = connection.cursor()

    curr.execute("""
        DELETE FROM treks
        WHERE id = ?
    """, (trek_id,))

    connection.commit()
    connection.close()




def get_pending_staff():

    connection = get_connection()
    curr = connection.cursor()

    curr.execute("""
        SELECT *
        FROM users
        WHERE role = ?
        AND approved = ?
    """, (
        "staff",
        0
    ))

    staff = curr.fetchall()

    connection.close()

    return staff




def approve_staff(staff_id):

    connection = get_connection()
    curr = connection.cursor()

    curr.execute("""
        UPDATE users
        SET approved = ?
        WHERE id = ?
    """, (
        1,
        staff_id
    ))

    connection.commit()
    connection.close()



def get_all_users():

    connection = get_connection()
    curr = connection.cursor()

    curr.execute("""
        SELECT *
        FROM users
        ORDER BY role, name
    """)

    users = curr.fetchall()

    connection.close()

    return users


def get_approved_staff():

    connection = get_connection()
    curr = connection.cursor()

    curr.execute("""
        SELECT *
        FROM users
        WHERE role = ?
        AND approved = ?
        ORDER BY name
    """, (
        "staff",
        1
    ))

    staff = curr.fetchall()

    connection.close()

    return staff


def assign_staff_to_trek(staff_id, trek_id):

    connection = get_connection()
    curr = connection.cursor()

    curr.execute("""
        UPDATE treks
        SET assigned_staff_id = ?,
                 status= 'Pending Acceptance'
        WHERE id = ?
    """, (
        staff_id,
        trek_id
    ))

    connection.commit()
    connection.close()




def get_staff_treks(staff_id):

    connection = get_connection()
    curr = connection.cursor()

    curr.execute("""
        SELECT *
        FROM treks
        WHERE assigned_staff_id = ?
        ORDER BY start_date
    """, (staff_id,))

    treks = curr.fetchall()

    connection.close()

    return treks


def update_trek_status(trek_id, status):

    connection = get_connection()
    curr = connection.cursor()

    curr.execute("""
        UPDATE treks
        SET status = ?
        WHERE id = ?
    """, (
        status,
        trek_id
    ))

    connection.commit()
    connection.close()