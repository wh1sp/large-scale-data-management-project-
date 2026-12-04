import os
from contextlib import contextmanager

import pandas as pd
import streamlit as st
from psycopg2.extras import RealDictCursor
from psycopg2.pool import SimpleConnectionPool

# Ensures connection to DB and creates minimum one connection with 5 total possible concurrent connections.
@st.cache_resource
def get_pool() -> SimpleConnectionPool:
    return SimpleConnectionPool(
        1, 5,
        host=os.getenv("PGHOST", "localhost"),
        port=os.getenv("PGPORT", "5432"),
        dbname=os.getenv("PGDATABASE", "dnd"),
        user=os.getenv("PGUSER", "postgres"),
        password=os.getenv("PGPASSWORD", "postgres"),
    )

# Handles connection through the User_query_page and also commits quieres that worked, rolls back exception and makes sure regardels that the connection
# goes back into the connection pool for other parts of the app to use.
@contextmanager
def get_conn():
    pool = get_pool()
    conn = pool.getconn()
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        pool.putconn(conn)

# opens cursor which is the object that sends SQL commands to the DB. runs SQL query passing values seperatly in params to prevent SQL injection.
def fetch_df(sql, params=None) -> pd.DataFrame:
    with get_conn() as conn, conn.cursor(cursor_factory=RealDictCursor) as cur:
        cur.execute(sql, params)
        return pd.DataFrame(cur.fetchall())

# used just for executing SQL queries (Insert, Update, Delete) not recieving anything
def execute(sql, params=None):
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute(sql, params)


# lookups for the select boxes
def get_characters():
    return fetch_df("SELECT character_id, name FROM characters ORDER BY name;")

def get_item_types():
    return fetch_df("SELECT item_type_id, name FROM item_types ORDER BY name;")

def get_rarities():
    return fetch_df("SELECT rarity_id, name FROM item_rarities ORDER BY name;")

def get_items():
    return fetch_df("SELECT item_id, name FROM items ORDER BY name;")


# SELECT queries (join / group by) 
def get_inventory(character_id):
    return fetch_df("""
        SELECT inv.inventory_id, c.name AS character_name, i.name AS item_name,
               it.name AS item_type, ir.name AS rarity, inv.quantity, inv.equipped
        FROM characters c
        JOIN inventory inv ON inv.character_id = c.character_id
        JOIN items i ON i.item_id = inv.item_id
        JOIN item_types it ON it.item_type_id = i.item_type_id
        JOIN item_rarities ir ON ir.rarity_id = i.rarity_id
        WHERE c.character_id = %s
        ORDER BY i.name;
    """, (character_id,))

def items_by_type(item_type_id):
    return fetch_df("""
        SELECT i.item_id, i.name, i.description, it.name AS item_type
        FROM items i JOIN item_types it ON it.item_type_id = i.item_type_id
        WHERE it.item_type_id = %s ORDER BY i.name;
    """, (item_type_id,))

def items_by_rarity(rarity_id):
    return fetch_df("""
        SELECT i.name, ir.name AS rarity, it.name AS item_type
        FROM items i
        JOIN item_rarities ir ON ir.rarity_id = i.rarity_id
        JOIN item_types it ON it.item_type_id = i.item_type_id
        WHERE ir.rarity_id = %s ORDER BY i.name;
    """, (rarity_id,))

def equipped_items(character_id):
    return fetch_df("""
        SELECT c.name AS character_name, i.name AS item_name, inv.quantity
        FROM inventory inv JOIN characters c ON c.character_id = inv.character_id
        JOIN items i ON i.item_id = inv.item_id
        WHERE c.character_id = %s AND inv.equipped = TRUE
        ORDER BY i.name;
    """, (character_id,))

def inventory_summary():
    return fetch_df("""
        SELECT c.character_id, c.name, COUNT(inv.inventory_id) AS distinct_inventory_entries,
               COALESCE(SUM(inv.quantity),0) AS total_item_quantity
        FROM characters c LEFT JOIN inventory inv ON inv.character_id = c.character_id
        GROUP BY c.character_id, c.name ORDER BY total_item_quantity DESC;
    """)

def items_per_type():
    return fetch_df("""
        SELECT it.item_type_id, it.name, COUNT(i.item_id) AS item_count
        FROM item_types it LEFT JOIN items i ON i.item_type_id = it.item_type_id
        GROUP BY it.item_type_id, it.name ORDER BY item_count DESC, it.name;
    """)

def items_per_rarity():
    return fetch_df("""
        SELECT ir.name AS rarity, COUNT(i.item_id) AS item_count
        FROM item_rarities ir LEFT JOIN items i ON i.rarity_id = ir.rarity_id
        GROUP BY ir.rarity_id, ir.name ORDER BY item_count DESC;
    """)

def characters_by_race_and_class():
    return fetch_df("""
        SELECT r.race_name, t.game_class, COUNT(c.character_id) AS character_count
        FROM characters c
        JOIN character_race r ON r.race_id = c.race_id
        JOIN character_type t ON t.type_id = c.type_id
        GROUP BY r.race_id, r.race_name, t.type_id, t.game_class
        ORDER BY character_count DESC;
    """)

# writes 
def add_inventory(character_id, quantity, item_id, equipped):
    execute("""
        INSERT INTO inventory(character_id, quantity, item_id, equipped)
        VALUES (%s, %s, %s, %s)
        ON CONFLICT (character_id, item_id)
        DO UPDATE SET quantity = inventory.quantity + EXCLUDED.quantity;
    """, (character_id, quantity, item_id, equipped))

def update_quantity(inventory_id, quantity):
    execute("UPDATE inventory SET quantity = %s WHERE inventory_id = %s;", (quantity, inventory_id))

def set_equipped(inventory_id, equipped):
    execute("UPDATE inventory SET equipped = %s WHERE inventory_id = %s;", (equipped, inventory_id))

def remove_inventory(inventory_id):
    execute("DELETE FROM inventory WHERE inventory_id = %s;", (inventory_id,))