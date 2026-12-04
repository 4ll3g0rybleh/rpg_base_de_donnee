"""Couche d'accès aux données MongoDB (DTO + requêtes).

Les classes de ce fichier représentent les documents stockés en base.
Les classes de jeu (game_classes.py) sont construites à partir de ces DTO.
"""
from dataclasses import dataclass
from typing import Dict, List, Any, Optional, TYPE_CHECKING
import sqlite3
if TYPE_CHECKING:
    from game_classes import Enemy, Equipable, Consumable




@dataclass
class CharacterDB:
    name: str
    hp: int
    defense: int
    attack: int

    def __dict__(self):
        return {
            "name": self.name,
            "hp": self.hp,
            "defense": self.defense,
            "attack": self.attack
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "CharacterDB":
        return cls(
            name=data["name"],
            hp=data["HP"],
            defense=data["DEF"],
            attack=data["ATTK"]
        )

    @classmethod
    def find_by_name(cls, cur, name: str) -> Optional["CharacterDB"]:
        result = cur.execute(f"""SELECT * FROM characters 
        WHERE characters.name='{name}'""")
        return cls.from_dict(result) if result else None

    @classmethod
    def find_all(cls, cur) -> List["CharacterDB"]:
        return [cls.from_dict(result) for result in cur.fetchall()]


@dataclass
class MonsterDB:
    name: str
    hp: int
    defense: int
    attack: int
    dropable: List["Item"]

    def __dict__(self):
        return {
            "name": self.name,
            "hp": self.hp,
            "defense": self.defense,
            "attack": self.attack,
            "dropable": [item.name for item in self.dropable]
        }

    @classmethod
    def from_dict(cls, cur, data: Dict) -> "MonsterDB":
        return cls(
            name=data["name"],
            hp=data["hp"],
            defense=data["defense"],
            attack=data["attack"],
            dropable=[Item.get_from_name(cur, item_name)
                      for item_name in data.get("dropable", [])]
        )
    
    @classmethod
    def find_all(cls, cur) -> List["MonsterDB"]:
        return [cls.from_dict(cur, result) for result in cur.fetchall()]

    @classmethod
    def find_by_name(cls, cur, name: str) -> Optional["MonsterDB"]:
        result = cur.execute(f"""SELECT * FROM monsters 
        JOIN dropable_items
            ON monsters.id=dropable_items.id_monster
        JOIN items
            ON items.id=dropable_items.id_item
        WHERE monsters.name = {name}""")
        return cls.from_dict(cur, result) if result else None

    def to_enemy(self, cur, difficulty: "Difficulty") -> "Enemy":
        """Construit un ennemi de jeu avec les multiplicateurs du lap appliqués."""
        from game_classes import Enemy
        hp = int(self.hp * difficulty.health_multiplier)
        return Enemy(
            name=self.name,
            hp=hp,
            max_hp=hp,
            attack=int(self.attack * difficulty.attack_multiplier),
            defense=int(self.defense * difficulty.defense_multiplier),
            dropables=[item.to_game_item(cur, difficulty.item_multiplier)
                       for item in self.dropable]
        )


@dataclass
class ScoreDB:
    player_name: str
    score: int

    def __dict__(self):
        return {
            "player_name": self.player_name,
            "score": self.score
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ScoreDB":
        return cls(player_name=data["player_name"], score=data["score"])

    @classmethod
    def get_leaderboard(cls, cur, limit: int = 10) -> List["ScoreDB"]:
        results = cur.execute(f"""SELECT * FROM scores ORDER BY score DESC LIMIT {limit}""")
        return [cls.from_dict(result) for result in results.fetchall()]

    def save(self, cur) -> None:
        cur.execute(f"""INSERT INTO scores
        (player_name, score)
        VALUES ({self.player_name}, {self.score})""")


@dataclass
class CharacterSaveDB:
    name: str
    hp: int
    equipement: List["Item"]

    def __dict__(self):
        return {
            "name": self.name,
            "hp": self.hp,
            "equipement": [item.name for item in self.equipement]
        }

    @classmethod
    def from_dict(cls, cur, data: Dict[str, Any]) -> "CharacterSaveDB":
        return cls(
            name=data["name"],
            hp=data["hp"],
            equipement=[Item.get_from_name(cur, item_name)
                        for item_name in data.get("equipement", [])]
        )


@dataclass
class MonsterSaveDB:
    name: str
    hp: int

    def __dict__(self):
        return {
            "name": self.name,
            "hp": self.hp
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "MonsterSaveDB":
        return cls(name=data["name"], hp=data["hp"])


@dataclass
class SaveDB:
    player_name: str
    score: int
    equipe: List[CharacterSaveDB]
    monsters: List[MonsterSaveDB]
    inventaire: List["Item"]
    vague_actuelle: int = 1

    def __dict__(self):
        return {
            "player_name": self.player_name,
            "score": self.score,
            "vague_actuelle": self.vague_actuelle,
            "equipe": [char.__dict__() for char in self.equipe],
            "monsters": [mon.__dict__() for mon in self.monsters],
            "inventaire": [item.name for item in self.inventaire]
        }

    @classmethod
    def from_dict(cls, cur, data: Dict[str, Any]) -> "SaveDB":
        return cls(
            player_name=data["player_name"],
            score=data.get("score", 0),
            vague_actuelle=data.get("vague_actuelle", 1),
            equipe=[CharacterSaveDB.from_dict(cur, char)
                    for char in data.get("equipe", [])],
            monsters=[MonsterSaveDB.from_dict(cur)
                      for mon in data.get("monsters", [])],
            inventaire=[Item.get_from_name(cur, item_name)
                        for item_name in data.get("inventaire", [])]
        )

    @classmethod
    def find_all(cls, cur) -> List["SaveDB"]:
        return [cls.from_dict(cur, result)
                for result in cur.fetchall()]

    @classmethod
    def find_by_player(cls, cur, player_name: str) -> Optional["SaveDB"]:
        result = cur.execute(f"""SELECT * FROM saves WHERE player_name ='{player_name}'""")
        return cls.from_dict(cur, result.fetchone()) if result else None

    def save(self, cur) -> None:
        # Une seule sauvegarde par joueur : on écrase l'ancienne
        cur.execute(f"""UPDATE saves SET 
            player_name = '{self.player_name}',
            score = {self.score},
            vague_actuelle = {self.vague_actuelle}
            WHERE player_name = '{self.player_name}'""")

    @classmethod
    def delete(cls, cur, player_name: str) -> None:
        cur.execute(f"""DELETE FROM saves WHERE player_name = '{player_name}'""")


@dataclass
class Item:
    name: str
    item_type: str
    rarity: str
    effect: Dict[str, int]
    consumable: bool

    def __dict__(self):
        return {
            "name": self.name,
            "item_type": self.item_type,
            "rarity": self.rarity,
            "effect": self.effect,
            "consumable": self.consumable
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Item":
        return cls(
            name=data["name"],
            item_type=data["item_type"],
            rarity=data["rarity"],
            effect=data["effect"],
            consumable=data["consumable"]
        )

    @classmethod
    def get_drop_rate(cls, cur, rarity: str) -> float:
        rarity_record = cur.execute(f"""SELECT drop_rate FROM rarities WHERE name = '{rarity}'""")
        if rarity_record is None:
            raise ValueError(f"Rareté inconnue : {rarity}")
        return float(rarity_record.get("drop_rate", 0))

    @classmethod
    def get_from_name(cls, cur, name: str) -> "Item":
        item_data = cur.execute(f"""SELECT * FROM items WHERE name = '{name}'""")
        if item_data is None:
            raise ValueError(f"Item inconnu : {name}")
        return cls.from_dict(item_data)

    def to_game_item(self, cur, item_multiplier: float = 1.0) -> "Equipable | Consumable":
        from game_classes import Consumable, Equipable
        item_class = Consumable if self.consumable else Equipable
        drop_rate = min(1.0, Item.get_drop_rate(
            cur, self.rarity) * item_multiplier)
        return item_class(
            name=self.name,
            item_type=self.item_type,
            stats=dict(self.effect),
            drop_rate=drop_rate,
            rarity=self.rarity
        )


@dataclass
class VagueDB:
    start_number: int
    end_number: int
    monsters: List[MonsterDB]

    def __dict__(self):
        return {
            "start_number": self.start_number,
            "end_number": self.end_number,
            "monsters": [mon.__dict__() for mon in self.monsters]
        }

    @classmethod
    def find_wave_number(cls, cur, vague_actuelle: int) -> int:
        """Ramène le numéro de vague dans [1, max_wave] (les vagues bouclent à chaque lap)."""
        max_wave = cls._get_max_wave(cur)
        return (vague_actuelle - 1) % max_wave + 1

    @classmethod
    def get_lap(cls, cur, vague_actuelle: int) -> int:
        return (vague_actuelle - 1) // cls._get_max_wave(cur) + 1

    @classmethod
    def get_wave(cls, cur, vague_bornee: int) -> Dict[str, Any]:
        wave = cur.execute(f"""SELECT * FROM waves
        JOIN wave_monsters 
            ON waves.id = wave_monsters.wave_id
        JOIN monsters 
            ON wave_monsters.monster_id = monsters.id
        WHERE start_number <= {vague_bornee} AND end_number >= {vague_bornee}""")
        if wave is None:
            raise ValueError(f"Aucune vague trouvée pour le numéro {vague_bornee}")
        return wave

    @classmethod
    def get_enemies(cls, cur, vague_bornee: int, lap: int) -> List["Enemy"]:
        wave = cls.get_wave(cur, vague_bornee)
        difficulty = Difficulty.get_difficulty(cur, lap)
        possible_monsters = [MonsterDB.from_dict(cur, mon)
                             for mon in wave.get("monsters", [])]
        return [mon.to_enemy(cur, difficulty) for mon in possible_monsters]

    @classmethod
    def _get_max_wave(cls, cur) -> int:
        max_wave_record = cur.execute("SELECT MAX(end_number) as max_wave FROM waves")
        if max_wave_record is None:
            raise ValueError(
                "Impossible de déterminer le nombre maximum de vagues")
        return max_wave_record.get("end_number", 1)


@dataclass
class Difficulty:
    lap: int
    health_multiplier: float
    attack_multiplier: float
    defense_multiplier: float
    item_multiplier: float

    def __dict__(self):
        return {
            "lap": self.lap,
            "health_multiplier": self.health_multiplier,
            "attack_multiplier": self.attack_multiplier,
            "defense_multiplier": self.defense_multiplier,
            "item_multiplier": self.item_multiplier
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Difficulty":
        return cls(
            lap=data["lap"],
            health_multiplier=data["health_multiplier"],
            attack_multiplier=data["attack_multiplier"],
            defense_multiplier=data["defense_multiplier"],
            item_multiplier=data["item_multiplier"]
        )

    @classmethod
    def get_difficulty(cls, cur, lap: int) -> "Difficulty":
        diff_record = cur.execute(f"""SELECT * FROM difficulty WHERE lap = {lap}""")
        if diff_record is None:
            # Au-delà du dernier lap défini, on garde la difficulté maximale
            diff_record = cur.execute("SELECT * FROM difficulty ORDER BY lap DESC LIMIT 1")
        if diff_record is None:
            raise ValueError(
                f"Impossible de trouver la difficulté pour le LAP {lap}")
        return cls.from_dict(diff_record)


@dataclass
class Rarity:
    name: str
    drop_rate: float

    def __dict__(self):
        return {
            "name": self.name,
            "drop_rate": self.drop_rate
        }
