from typing import Optional, Union
import asyncpg
from asyncpg import Connection
from asyncpg.pool import Pool
from data import config

class Database:
    def __init__(self):
        self.pool: Optional[Pool] = None

    async def create(self):
        """Initialize the database connection pool"""
        self.pool = await asyncpg.create_pool(
            user=config.DB_USER,
            password=config.DB_PASS,
            host=config.DB_HOST,
            database=config.DB_NAME,
            min_size=1,
            max_size=10,
        )

    async def execute(self, command: str, *args,
                      fetch: bool = False,
                      fetchval: bool = False,
                      fetchrow: bool = False,
                      execute: bool = False):
        """Execute SQL queries with different fetch options"""
        async with self.pool.acquire() as connection:
            async with connection.transaction():
                if fetch:
                    return await connection.fetch(command, *args)
                if fetchval:
                    return await connection.fetchval(command, *args)
                if fetchrow:
                    return await connection.fetchrow(command, *args)
                if execute:
                    return await connection.execute(command, *args)

    async def create_table_users(self):
        """Create the Users table if it does not exist"""
        sql = """
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            full_name VARCHAR(255) NOT NULL,
            username VARCHAR(255),
            telegram_id BIGINT NOT NULL UNIQUE
        );
        """
        await self.execute(sql, execute=True)

    @staticmethod
    def format_args(sql: str, parameters: dict):
        """Helper function to format SQL queries with parameters"""
        sql += " AND ".join([f"{key} = ${idx}" for idx, key in enumerate(parameters.keys(), start=1)])
        return sql, tuple(parameters.values())

    async def add_user(self, full_name: str, username: Optional[str], telegram_id: int):
        """Insert a new user into the Users table"""
        sql = "INSERT INTO users (full_name, username, telegram_id) VALUES ($1, $2, $3) RETURNING *"
        return await self.execute(sql, full_name, username, telegram_id, fetchrow=True)

    async def select_all_users(self):
        """Retrieve all users from the Users table"""
        sql = "SELECT * FROM users"
        return await self.execute(sql, fetch=True)

    async def select_user(self, **kwargs):
        """Retrieve a single user based on specific conditions"""
        sql = "SELECT * FROM users WHERE "
        sql, parameters = self.format_args(sql, parameters=kwargs)
        return await self.execute(sql, *parameters, fetchrow=True)

    async def count_users(self):
        """Count the total number of users"""
        sql = "SELECT COUNT(*) FROM users"
        return await self.execute(sql, fetchval=True)

    async def update_user_username(self, username: str, telegram_id: int):
        """Update a user's username"""
        sql = "UPDATE users SET username = $1 WHERE telegram_id = $2"
        return await self.execute(sql, username, telegram_id, execute=True)

    async def delete_users(self):
        """Delete all users from the Users table"""
        sql = "DELETE FROM users"
        await self.execute(sql, execute=True)

    async def drop_users(self):
        """Drop the Users table"""
        sql = "DROP TABLE users"
        await self.execute(sql, execute=True)
