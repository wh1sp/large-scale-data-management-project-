import streamlit as st
import db

st.title("Character Log")

query = st.selectbox(
    "What would you like to see?",
    [
        "Character inventory",
        "Items by type",
        "Items by rarity",
        "Equipped items (by character)",
        "Inventory summary (all characters)",
        "Items per type",
        "Items per rarity",
        "Character per race and class"
        
    ],
    index=None,
    placeholder="Make a selection..."
)

df = None  # will hold whatever DataFrame we build

if query == "Character inventory":
    chars = db.get_characters()
    char_id = st.selectbox(
        "Character",
        chars["character_id"],
        format_func=lambda cid: chars.loc[chars.character_id == cid, "name"].iloc[0],
        index=None,
        placeholder="Select a character..."
    )
    df = db.get_inventory(char_id)

elif query == "Items by type":
    types = db.get_item_types()
    type_id = st.selectbox(
        "Item type",
        types["item_type_id"],
        format_func=lambda tid: types.loc[types.item_type_id == tid, "name"].iloc[0],
        index=None,
        placeholder="Select an Item..."
    )
    df = db.items_by_type(type_id)

elif query == "Items by rarity":
    rarities = db.get_rarities()
    rarity_id = st.selectbox(
        "Rarity",
        rarities["rarity_id"],
        format_func=lambda rid: rarities.loc[rarities.rarity_id == rid, "name"].iloc[0],
        index=None,
        placeholder="Make a selection..."
    )
    df = db.items_by_rarity(rarity_id)

elif query == "Equipped items (by character)":
    chars = db.get_characters()
    char_id = st.selectbox(
        "character",
        chars["character_id"],
        format_func=lambda cid: chars.loc[chars.character_id == cid, "name"].iloc[0],
        index=None,
        placeholder="Select a character..."
    )
    df = db.equipped_items(char_id)

elif query == "Inventory summary (all characters)":
    df = db.inventory_summary()

elif query == "Items per type":
    df = db.items_per_type()

elif query == "Items per rarity":
    df = db.items_per_rarity()

elif query == "Character per race and class":
    df = db.characters_by_race_and_class()

# Display the result
if df is not None:
    if df.empty:
        st.info("No results found.")
    else:
        st.dataframe(df, use_container_width=True)