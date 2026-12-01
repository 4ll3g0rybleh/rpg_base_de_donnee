import sqlite3
from pathlib import Path


DATABASE_PATH = Path(__file__).resolve().with_name("db.db")
SCHEMA_PATH = Path(__file__).resolve().with_name("jeu_db.sql")

CHARACTERS = [
    ("Guerrier", 100, 10, 15),
    ("Mage", 80, 5, 20),
    ("Archer", 90, 7, 18),
    ("Voleur", 85, 8, 22),
    ("Paladin", 110, 12, 14),
    ("Sorcier", 70, 3, 25),
    ("Chevalier", 120, 15, 17),
    ("Moine", 95, 9, 19),
    ("Berserker", 105, 6, 23),
    ("Chasseur", 100, 11, 16),
    ("Druide", 90, 8, 18),
    ("Nécromancien", 75, 4, 24),
    ("Barde", 85, 6, 15),
    ("Samouraï", 100, 10, 21),
    ("Templier", 115, 14, 16),
]

ITEMS = [
    ("Potion de soin", "consommable", "commune", {"hp": 50}, True),
    ("Épée en fer rouillée", "arme", "commune", {"attack": 5}, False),
    ("Bouclier en bois", "armure", "commune", {"defense": 3}, False),
    ("Anneau magique", "accessoire", "rare", {"attack": 10, "defense": 5}, False),
    ("Bouclier en acier", "armure", "rare", {"defense": 10}, False),
    ("Arc long", "arme", "rare", {"attack": 12}, False),
    ("Dague empoisonnée", "arme", "épique", {"attack": 20}, False),
    ("Bouclier en mithril", "armure", "épique", {"defense": 20}, False),
    ("Excalibur", "arme", "légendaire", {"attack": 150, "defense": -50}, False),
    ("Cape d'invisibilité", "armure", "épique", {"defense": 20}, False),
    ("Bottes de vitesse", "armure", "rare", {"defense": 5, "attack": 5}, False),
    ("Lame Vorpaline", "arme", "légendaire", {"attack": 200, "defense": -500}, False),
    ("Grande potion de soin", "consommable", "rare", {"hp": 150}, True),
    ("Élixir de force", "consommable", "rare", {"attack": 10}, True),
    ("Hache de guerre", "arme", "rare", {"attack": 15}, False),
    ("Casque en fer", "armure", "commune", {"defense": 4}, False),
    ("Amulette du dragon", "accessoire", "épique", {"attack": 15, "defense": 15}, False),
    ("Bâton de l'archimage", "arme", "légendaire", {"attack": 120, "hp": 50}, False),
]

RARITIES = [
    ("commune", 0.7),
    ("rare", 0.25),
    ("épique", 0.04),
    ("légendaire", 0.01),
]

MONSTERS = [
    ("Goblin", 50, 5, 10, ["Potion de soin", "Épée en fer rouillée"]),
    ("Orc", 120, 8, 20, ["Épée en fer rouillée", "Bouclier en bois"]),
    ("Dragon", 300, 20, 35, ["Bouclier en bois", "Excalibur", "Lame Vorpaline"]),
    ("Zombie", 70, 6, 12, ["Potion de soin", "Bouclier en bois"]),
    ("Troll", 200, 15, 25, ["Épée en fer rouillée", "Bouclier en acier"]),
    ("Spectre", 100, 10, 18, ["Anneau magique", "Cape d'invisibilité"]),
    ("Golem", 250, 25, 30, ["Bouclier en acier", "Bouclier en mithril"]),
    ("Vampire", 150, 12, 22, ["Arc long", "Dague empoisonnée"]),
    ("Loup-Garou", 180, 18, 28, ["Dague empoisonnée", "Bottes de vitesse"]),
    ("Squelette", 90, 7, 15, ["Potion de soin", "Épée en fer rouillée"]),
    ("Araignée géante", 80, 6, 14, ["Potion de soin", "Casque en fer"]),
    ("Minotaure", 220, 16, 27, ["Hache de guerre", "Grande potion de soin"]),
    ("Liche", 200, 14, 32, ["Élixir de force", "Bâton de l'archimage"]),
    ("Hydre", 280, 19, 33, ["Amulette du dragon", "Excalibur"]),
    ("Gargouille", 160, 22, 20, ["Bouclier en acier", "Casque en fer"]),
]

WAVES = [
    (1, 5, ["Goblin", "Orc"]),
    (6, 10, ["Zombie", "Squelette"]),
    (11, 15, ["Troll", "Spectre"]),
    (16, 20, ["Golem", "Vampire"]),
    (21, 25, ["Loup-Garou"]),
    (26, 30, ["Dragon"]),
]

DIFFICULTIES = [
    (1, 1.0, 1.0, 1.0, 1.0),
    (2, 1.2, 1.1, 1.1, 1.0),
    (3, 1.5, 1.3, 1.2, 1.0),
    (4, 1.8, 1.5, 1.35, 1.1),
    (5, 2.2, 1.8, 1.5, 1.2),
    (6, 2.7, 2.1, 1.7, 1.3),
    (7, 3.3, 2.5, 1.9, 1.4),
    (8, 4.0, 3.0, 2.2, 1.5),
    (9, 5.0, 3.6, 2.5, 1.6),
    (10, 6.0, 4.2, 2.8, 1.8),
]

SCORES = [
    ("Player1", 100),
    ("Player2", 200),
    ("Player3", 150),
]

SAVES = [
    {
        "player": "Player1",
        "score": 100,
        "team": [
            ("Guerrier", 100, ["Épée en fer rouillée", "Bouclier en bois"]),
            ("Mage", 80, ["Anneau magique"]),
            ("Archer", 90, ["Arc long"]),
        ],
        "monsters": [("Goblin", 50), ("Orc", 120)],
        "inventory": ["Potion de soin", "Potion de soin"],
    },
    {
        "player": "Player2",
        "score": 200,
        "team": [
            ("Paladin", 110, ["Bouclier en acier"]),
            ("Sorcier", 60, ["Amulette du dragon"]),
            ("Voleur", 85, ["Dague empoisonnée"]),
        ],
        "monsters": [("Troll", 150), ("Spectre", 100)],
        "inventory": ["Grande potion de soin", "Élixir de force"],
    },
    {
        "player": "Player3",
        "score": 150,
        "team": [
            ("Chevalier", 120, ["Bouclier en mithril", "Casque en fer"]),
            ("Druide", 90, ["Bottes de vitesse"]),
        ],
        "monsters": [("Zombie", 70), ("Squelette", 45)],
        "inventory": ["Potion de soin"],
    },
]

TABLES = (
    "items_effects", "dropable_items", "items", "characters", "monsters",
    "wave_monsters", "waves", "difficutly", "rarities", "scores", "saves",
    "teams", "team_character", "equipment", "save_monsters", "inventory",
)


def has_rows(connection):
    return any(
        connection.execute(
            f'SELECT EXISTS(SELECT 1 FROM "{table}" LIMIT 1)'
        ).fetchone()[0]
        for table in TABLES
    )


def populate(connection):
    connection.executemany(
        "INSERT INTO characters (id, name, ATTK, DEF, HP) VALUES (?, ?, ?, ?, ?)",
        [
            (index, name, attack, defense, hp)
            for index, (name, hp, defense, attack) in enumerate(CHARACTERS, 1)
        ],
    )
    connection.executemany(
        "INSERT INTO rarities (id, name, drop_rate) VALUES (?, ?, ?)",
        [(index, name, rate) for index, (name, rate) in enumerate(RARITIES, 1)],
    )

    item_ids = {item[0]: index for index, item in enumerate(ITEMS, 1)}
    effect_rows = []
    item_rows = []
    for item_id, (name, item_type, rarity, effects, consumable) in enumerate(ITEMS, 1):
        first_effect_id = len(effect_rows) + 1 if effects else None
        item_rows.append((
            item_id, name, item_type, rarity, first_effect_id, int(consumable)
        ))
        for stat, value in effects.items():
            effect_rows.append((len(effect_rows) + 1, item_id, stat, value))
    connection.executemany(
        """INSERT INTO items
           (id, name, item_type, rarity, id_effects, consumable)
           VALUES (?, ?, ?, ?, ?, ?)""",
        item_rows,
    )
    connection.executemany(
        "INSERT INTO items_effects (id, id_item, stat, value) VALUES (?, ?, ?, ?)",
        effect_rows,
    )

    monster_ids = {monster[0]: index for index, monster in enumerate(MONSTERS, 1)}
    drop_rows = []
    monster_rows = []
    for monster_id, (name, hp, defense, attack, drop_names) in enumerate(MONSTERS, 1):
        first_drop_id = len(drop_rows) + 1 if drop_names else None
        monster_rows.append((monster_id, name, attack, defense, hp, first_drop_id))
        for item_name in drop_names:
            drop_rows.append((
                len(drop_rows) + 1, monster_id, item_ids[item_name]
            ))
    connection.executemany(
        """INSERT INTO monsters
           (id, name, ATTK, DEF, HP, id_dropables)
           VALUES (?, ?, ?, ?, ?, ?)""",
        monster_rows,
    )
    connection.executemany(
        "INSERT INTO dropable_items (id, id_monster, id_item) VALUES (?, ?, ?)",
        drop_rows,
    )

    wave_monster_rows = []
    wave_rows = []
    for wave_id, (start, end, monster_names) in enumerate(WAVES, 1):
        first_wave_monster_id = len(wave_monster_rows) + 1
        wave_rows.append((wave_id, start, end, first_wave_monster_id))
        for monster_name in monster_names:
            wave_monster_rows.append((
                len(wave_monster_rows) + 1, wave_id, monster_ids[monster_name]
            ))
    connection.executemany(
        "INSERT INTO waves (id, start, end, id_monsters) VALUES (?, ?, ?, ?)",
        wave_rows,
    )
    connection.executemany(
        "INSERT INTO wave_monsters (id, id_wave, id_monster) VALUES (?, ?, ?)",
        wave_monster_rows,
    )

    connection.executemany(
        """INSERT INTO difficutly
           (id, lap, health_multiplier, attack_multiplier,
            defense_multiplier, item_mutiplier)
           VALUES (?, ?, ?, ?, ?, ?)""",
        [
            (index, lap, health, attack, defense, item)
            for index, (lap, health, attack, defense, item)
            in enumerate(DIFFICULTIES, 1)
        ],
    )
    connection.executemany(
        "INSERT INTO scores (id, player_name, score) VALUES (?, ?, ?)",
        [
            (index, player, score)
            for index, (player, score) in enumerate(SCORES, 1)
        ],
    )

    save_monster_rows = []
    inventory_rows = []
    team_rows = []
    team_character_rows = []
    equipment_rows = []
    save_rows = []
    for save_id, save in enumerate(SAVES, 1):
        team_id = save_id
        first_character_id = len(team_character_rows) + 1
        first_monster_id = len(save_monster_rows) + 1
        first_inventory_id = len(inventory_rows) + 1
        save_rows.append((
            save_id, save["player"], save["score"], team_id,
            first_monster_id, first_inventory_id,
        ))
        team_rows.append((team_id, save_id, first_character_id))

        for name, hp, equipment_names in save["team"]:
            character_id = len(team_character_rows) + 1
            first_equipment_id = len(equipment_rows) + 1 if equipment_names else None
            team_character_rows.append((
                character_id, team_id, name, hp, first_equipment_id
            ))
            for item_name in equipment_names:
                equipment_rows.append((
                    len(equipment_rows) + 1, character_id, item_name
                ))
        for name, hp in save["monsters"]:
            save_monster_rows.append((
                len(save_monster_rows) + 1, save_id, name, hp
            ))
        for item_name in save["inventory"]:
            inventory_rows.append((
                len(inventory_rows) + 1, save_id, item_ids[item_name]
            ))

    connection.executemany(
        """INSERT INTO saves
           (id, player_name, score, id_team, id_monsters, id_inventory)
           VALUES (?, ?, ?, ?, ?, ?)""",
        save_rows,
    )
    connection.executemany(
        "INSERT INTO teams (id, id_save, id_team_character) VALUES (?, ?, ?)",
        team_rows,
    )
    connection.executemany(
        """INSERT INTO team_character
           (id, id_team, name, HP, id_equipment)
           VALUES (?, ?, ?, ?, ?)""",
        team_character_rows,
    )
    connection.executemany(
        "INSERT INTO equipment (id, id_team_character, name) VALUES (?, ?, ?)",
        equipment_rows,
    )
    connection.executemany(
        "INSERT INTO save_monsters (id, id_save, name, HP) VALUES (?, ?, ?, ?)",
        save_monster_rows,
    )
    connection.executemany(
        "INSERT INTO inventory (id, id_save, id_item) VALUES (?, ?, ?)",
        inventory_rows,
    )


def main():
    if not SCHEMA_PATH.is_file():
        raise FileNotFoundError(f"Schema not found: {SCHEMA_PATH}")

    connection = sqlite3.connect(DATABASE_PATH)
    try:
        connection.execute("PRAGMA foreign_keys = OFF")
        connection.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
        if has_rows(connection):
            raise RuntimeError(
                f"{DATABASE_PATH} already contains rows; no data was changed."
            )
        with connection:
            populate(connection)
    finally:
        connection.close()

    print(f"Populated {DATABASE_PATH} with the seed data from db_init.py.")


if __name__ == "__main__":
    main()
