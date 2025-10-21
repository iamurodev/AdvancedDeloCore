import asyncio
from utils.db_api.postgresql import Database

async def test():
    db = Database()
    await db.create()

    print("Creating Users table...")
    await db.create_table_users()
    print("Table created successfully.")

    print("Adding users...")
    await db.add_user("Anvar", "sariqdev", 123456789)
    await db.add_user("Olim", "olim223", 12341123)
    await db.add_user("Alice", "alice123", 131231)
    await db.add_user("Bob", "bob_dev", 23324234)
    await db.add_user("John Doe", "JohnDoe", 4388229)
    print("Users added successfully.")

    users = await db.select_all_users()
    print(f"All users: {users}")

    user = await db.select_user(id=5)
    print(f"Selected user: {user}")

    count = await db.count_users()
    print(f"Total users: {count}")

    print("Updating a user's username...")
    await db.update_user_username("john_updated", 4388229)
    print("Username updated.")

    print("Deleting all users...")
    await db.delete_users()
    print("All users deleted.")

asyncio.run(test())
