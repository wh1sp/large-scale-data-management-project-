
-- get the invertory for a selected character join and a where 
SELECT c.name AS character_name, i.name AS item_name, it.name AS item_type,
       ir.name AS rarity, inv.quantity, inv.equipped
FROM characters c
JOIN inventory inv ON inv.character_id = c.character_id
JOIN items i ON i.item_id = inv.item_id
JOIN item_types it ON it.item_type_id = i.item_type_id
JOIN item_rarities ir ON ir.rarity_id = i.rarity_id
WHERE c.character_id = %s
ORDER BY i.name;

-- items by type join and a where
SELECT i.item_id, i.name, i.description, it.name AS item_type
FROM items i JOIN item_types it ON it.item_type_id = i.item_type_id
WHERE it.item_type_id = %s ORDER BY i.name;

-- items by rarity join and a where
SELECT i.name, ir.name AS rarity, it.name AS item_type
FROM items i
JOIN item_rarities ir ON ir.rarity_id = i.rarity_id
JOIN item_types it ON it.item_type_id = i.item_type_id
WHERE ir.rarity_id = %s ORDER BY i.name;

-- count of distinct inventory entries and total item quantity for each character left join and group by
SELECT c.character_id, c.name, COUNT(inv.inventory_id) AS distinct_inventory_entries,
       COALESCE(SUM(inv.quantity),0) AS total_item_quantity
FROM characters c LEFT JOIN inventory inv ON inv.character_id = c.character_id
GROUP BY c.character_id, c.name ORDER BY total_item_quantity DESC;

-- number of catalog items by type join and group by
SELECT it.item_type_id, it.name, COUNT(i.item_id) AS item_count
FROM item_types it LEFT JOIN items i ON i.item_type_id = it.item_type_id
GROUP BY it.item_type_id, it.name ORDER BY item_count DESC, it.name;

-- number of catalog items by rarity join and group by
SELECT ir.name AS rarity, COUNT(i.item_id) AS item_count
FROM item_rarities ir LEFT JOIN items i ON i.rarity_id = ir.rarity_id
GROUP BY ir.rarity_id, ir.name ORDER BY item_count DESC;

-- character count by race and type join and group by
SELECT r.race_name, t.game_class, COUNT(c.character_id) AS character_count
FROM characters c
JOIN character_race r ON r.race_id = c.race_id
JOIN character_type t ON t.type_id = c.type_id
GROUP BY r.race_id, r.race_name, t.type_id, t.game_class
ORDER BY character_count DESC;

-- equipped items for a selected character join and a where
SELECT c.name AS character_name, i.name AS item_name, inv.quantity
FROM inventory inv JOIN characters c ON c.character_id = inv.character_id
JOIN items i ON i.item_id = inv.item_id
WHERE c.character_id = %s AND inv.equipped = TRUE
ORDER BY i.name;

-- insert a new inventory entry with conflict handling
INSERT INTO inventory(character_id, quantity, item_id, equipped)
VALUES (%s, %s, %s, %s)
ON CONFLICT (character_id, item_id)
DO UPDATE SET quantity = inventory.quantity + EXCLUDED.quantity;

-- update quantity 
UPDATE inventory SET quantity = %s WHERE inventory_id = %s;

-- equip/unequip an inventory entry
UPDATE inventory SET equipped = %s WHERE inventory_id = %s;

-- remove an inventory entry
DELETE FROM inventory WHERE inventory_id = %s;
