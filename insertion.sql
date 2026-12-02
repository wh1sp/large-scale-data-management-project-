\copy users(user_id,name) FROM 'data/users.csv' WITH (FORMAT csv, HEADER true);
\copy character_race(race_id,race_name) FROM 'data/character_race.csv' WITH (FORMAT csv, HEADER true);
\copy character_type(type_id,game_class) FROM 'data/character_type.csv' WITH (FORMAT csv, HEADER true);
\copy item_types(item_type_id,name,description) FROM 'data/item_types.csv' WITH (FORMAT csv, HEADER true);
\copy item_rarities(rarity_id,name,description) FROM 'data/item_rarities.csv' WITH (FORMAT csv, HEADER true);
\copy characters(character_id,name,description,user_id,type_id,race_id,level,experience) FROM 'data/characters.csv' WITH (FORMAT csv, HEADER true);
\copy items(item_id,name,description,item_type_id,rarity_id) FROM 'data/items.csv' WITH (FORMAT csv, HEADER true);
\copy inventory(inventory_id,character_id,quantity,item_id,equipped) FROM 'data/inventory.csv' WITH (FORMAT csv, HEADER true);

SELECT setval(pg_get_serial_sequence('users','user_id'), (SELECT MAX(user_id) FROM users));
SELECT setval(pg_get_serial_sequence('character_race','race_id'), (SELECT MAX(race_id) FROM character_race));
SELECT setval(pg_get_serial_sequence('character_type','type_id'), (SELECT MAX(type_id) FROM character_type));
SELECT setval(pg_get_serial_sequence('item_types','item_type_id'), (SELECT MAX(item_type_id) FROM item_types));
SELECT setval(pg_get_serial_sequence('item_rarities','rarity_id'), (SELECT MAX(rarity_id) FROM item_rarities));
SELECT setval(pg_get_serial_sequence('characters','character_id'), (SELECT MAX(character_id) FROM characters));
SELECT setval(pg_get_serial_sequence('items','item_id'), (SELECT MAX(item_id) FROM items));
SELECT setval(pg_get_serial_sequence('inventory','inventory_id'), (SELECT MAX(inventory_id) FROM inventory));
