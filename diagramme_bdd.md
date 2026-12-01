# Untitled Diagram documentation
## Summary

- [Introduction](#introduction)
- [Database Type](#database-type)
- [Table Structure](#table-structure)
	- [items_effects](#items_effects)
	- [dropable_items](#dropable_items)
	- [items](#items)
	- [characters](#characters)
	- [monsters](#monsters)
	- [wave_monsters](#wave_monsters)
	- [waves](#waves)
	- [difficutly](#difficutly)
	- [rarities](#rarities)
	- [scores](#scores)
	- [saves](#saves)
	- [teams](#teams)
	- [team_character](#team_character)
	- [equipment](#equipment)
	- [save_monsters](#save_monsters)
	- [inventory](#inventory)
- [Relationships](#relationships)
- [Database Diagram](#database-diagram)

## Introduction

## Database type

- **Database system:** SQLite
## Table structure

### items_effects

| Name        | Type        | Settings                       | References                | Note |
| ----------- | ----------- | ------------------------------ | ------------------------- | ---- |
| **id**      | INTEGER     | 🔑 PK, not null, autoincrement | fk_items_effects_id_items |      |
| **id_item** | INTEGER     | null                           |                           |      |
| **stat**    | TEXT(65535) | null                           |                           |      |
| **value**   | NUMERIC     | null                           |                           |      | 


### dropable_items

| Name           | Type    | Settings                       | References                    | Note |
| -------------- | ------- | ------------------------------ | ----------------------------- | ---- |
| **id**         | INTEGER | 🔑 PK, not null, autoincrement | fk_dropable_items_id_monsters |      |
| **id_monster** | INTEGER | null                           |                               |      |
| **id_item**    | INTEGER | null                           |                               |      | 


### items

| Name           | Type        | Settings                       | References                                                                   | Note |
| -------------- | ----------- | ------------------------------ | ---------------------------------------------------------------------------- | ---- |
| **id**         | INTEGER     | 🔑 PK, not null, autoincrement | fk_items_id_dropable_items, fk_items_id_items_effects, fk_items_id_inventory |      |
| **name**       | TEXT(65535) | null                           |                                                                              |      |
| **item_type**  | TEXT(65535) | null                           |                                                                              |      |
| **rarity**     | TEXT(65535) | null                           |                                                                              |      |
| **id_effects** | INTEGER     | null                           |                                                                              |      |
| **consumable** | BOOLEAN     | null                           |                                                                              |      | 


### characters

| Name     | Type        | Settings                       | References | Note |
| -------- | ----------- | ------------------------------ | ---------- | ---- |
| **id**   | INTEGER     | 🔑 PK, not null, autoincrement |            |      |
| **name** | TEXT(65535) | null                           |            |      |
| **ATTK** | NUMERIC     | null                           |            |      |
| **DEF**  | NUMERIC     | null                           |            |      |
| **HP**   | NUMERIC     | null                           |            |      | 


### monsters

| Name             | Type        | Settings                       | References                                                  | Note |
| ---------------- | ----------- | ------------------------------ | ----------------------------------------------------------- | ---- |
| **id**           | INTEGER     | 🔑 PK, not null, autoincrement | fk_monsters_id_dropable_items, fk_monsters_id_wave_monsters |      |
| **name**         | TEXT(65535) | null                           |                                                             |      |
| **ATTK**         | NUMERIC     | null                           |                                                             |      |
| **DEF**          | NUMERIC     | null                           |                                                             |      |
| **HP**           | NUMERIC     | null                           |                                                             |      |
| **id_dropables** | INTEGER     | null                           |                                                             |      | 


### wave_monsters

| Name           | Type    | Settings                       | References | Note |
| -------------- | ------- | ------------------------------ | ---------- | ---- |
| **id**         | INTEGER | 🔑 PK, not null, autoincrement |            |      |
| **id_wave**    | INTEGER | null                           |            |      |
| **id_monster** | INTEGER | null                           |            |      | 


### waves

| Name            | Type    | Settings                       | References                | Note |
| --------------- | ------- | ------------------------------ | ------------------------- | ---- |
| **id**          | INTEGER | 🔑 PK, not null, autoincrement | fk_waves_id_wave_monsters |      |
| **start**       | INTEGER | null                           |                           |      |
| **end**         | INTEGER | null                           |                           |      |
| **id_monsters** | INTEGER | null                           |                           |      | 


### difficutly

| Name                   | Type    | Settings                       | References | Note |
| ---------------------- | ------- | ------------------------------ | ---------- | ---- |
| **id**                 | INTEGER | 🔑 PK, not null, autoincrement |            |      |
| **lap**                | INTEGER | null                           |            |      |
| **health_multiplier**  | NUMERIC | null                           |            |      |
| **attack_multiplier**  | NUMERIC | null                           |            |      |
| **defense_multiplier** | NUMERIC | null                           |            |      |
| **item_mutiplier**     | NUMERIC | null                           |            |      | 


### rarities

| Name          | Type        | Settings                       | References | Note |
| ------------- | ----------- | ------------------------------ | ---------- | ---- |
| **id**        | INTEGER     | 🔑 PK, not null, autoincrement |            |      |
| **name**      | TEXT(65535) | null                           |            |      |
| **drop_rate** | NUMERIC     | null                           |            |      | 


### scores

| Name            | Type        | Settings                       | References | Note |
| --------------- | ----------- | ------------------------------ | ---------- | ---- |
| **id**          | INTEGER     | 🔑 PK, not null, autoincrement |            |      |
| **player_name** | TEXT(65535) | null                           |            |      |
| **score**       | NUMERIC     | null                           |            |      | 


### saves

| Name             | Type        | Settings                       | References                                                          | Note |
| ---------------- | ----------- | ------------------------------ | ------------------------------------------------------------------- | ---- |
| **id**           | INTEGER     | 🔑 PK, not null, autoincrement | fk_saves_id_teams, fk_saves_id_save_monsters, fk_saves_id_inventory |      |
| **player_name**  | TEXT(65535) | null                           |                                                                     |      |
| **score**        | NUMERIC     | null                           |                                                                     |      |
| **id_team**      | INTEGER     | null                           | fk_saves_id_team_teams                                              |      |
| **id_monsters**  | INTEGER     | null                           | fk_saves_id_monsters_save_monsters                                  |      |
| **id_inventory** | INTEGER     | null                           | fk_saves_id_inventory_inventory                                     |      | 


### teams

| Name                  | Type    | Settings                       | References                            | Note |
| --------------------- | ------- | ------------------------------ | ------------------------------------- | ---- |
| **id**                | INTEGER | 🔑 PK, not null, autoincrement | fk_teams_id_team_characters           |      |
| **id_save**           | INTEGER | null                           |                                       |      |
| **id_team_character** | INTEGER | null                           | fk_teams_id_character_team_characters |      | 


### team_character

| Name             | Type        | Settings                       | References                      | Note |
| ---------------- | ----------- | ------------------------------ | ------------------------------- | ---- |
| **id**           | INTEGER     | 🔑 PK, not null, autoincrement | fk_team_characters_id_equipment |      |
| **id_team**      | INTEGER     | null                           |                                 |      |
| **name**         | TEXT(65535) | null                           |                                 |      |
| **HP**           | NUMERIC     | null                           |                                 |      |
| **id_equipment** | INTEGER     | null                           |                                 |      | 


### equipment

| Name                  | Type        | Settings                       | References                      | Note |
| --------------------- | ----------- | ------------------------------ | ------------------------------- | ---- |
| **id**                | INTEGER     | 🔑 PK, not null, autoincrement | fk_equipment_id_team_characters |      |
| **id_team_character** | INTEGER     | null                           |                                 |      |
| **item_name**         | TEXT(65535) | null                           | fk_equipment_item_name_items    |      | 


### save_monsters

| Name        | Type        | Settings                       | References | Note |
| ----------- | ----------- | ------------------------------ | ---------- | ---- |
| **id**      | INTEGER     | 🔑 PK, not null, autoincrement |            |      |
| **id_save** | INTEGER     | null                           |            |      |
| **nom**     | TEXT(65535) | null                           |            |      |
| **HP**      | NUMERIC     | null                           |            |      | 


### inventory

| Name        | Type    | Settings                       | References | Note |
| ----------- | ------- | ------------------------------ | ---------- | ---- |
| **id**      | INTEGER | 🔑 PK, not null, autoincrement |            |      |
| **id_save** | INTEGER | null                           |            |      |
| **id_item** | INTEGER | null                           |            |      | 


## Relationships

- **items to dropable_items**: one_to_many
- **items to items_effects**: one_to_many
- **items_effects to items**: one_to_many
- **monsters to dropable_items**: one_to_many
- **dropable_items to monsters**: one_to_many
- **waves to wave_monsters**: one_to_many
- **monsters to wave_monsters**: one_to_many
- **saves to teams**: one_to_many
- **teams to team_character**: many_to_one
- **teams to team_character**: one_to_many
- **equipment to team_character**: one_to_many
- **team_character to equipment**: one_to_many
- **saves to teams**: many_to_one
- **saves to save_monsters**: one_to_many
- **saves to save_monsters**: many_to_one
- **items to inventory**: one_to_many
- **saves to inventory**: one_to_many
- **saves to inventory**: many_to_one
- **equipment to items**: one_to_one

## Database Diagram

```mermaid
erDiagram
	items ||--o{ dropable_items : references
	items ||--o{ items_effects : references
	items_effects ||--o{ items : references
	monsters ||--o{ dropable_items : references
	dropable_items ||--o{ monsters : references
	waves ||--o{ wave_monsters : references
	monsters ||--o{ wave_monsters : references
	saves ||--o{ teams : references
	teams }o--|| team_character : references
	teams ||--o{ team_character : references
	equipment ||--o{ team_character : references
	team_character ||--o{ equipment : references
	saves }o--|| teams : references
	saves ||--o{ save_monsters : references
	saves }o--|| save_monsters : references
	items ||--o{ inventory : references
	saves ||--o{ inventory : references
	saves }o--|| inventory : references
	equipment ||--|| items : references

	items_effects {
		INTEGER id
		INTEGER id_item
		TEXT(65535) stat
		NUMERIC value
	}

	dropable_items {
		INTEGER id
		INTEGER id_monster
		INTEGER id_item
	}

	items {
		INTEGER id
		TEXT(65535) name
		TEXT(65535) item_type
		TEXT(65535) rarity
		INTEGER id_effects
		BOOLEAN consumable
	}

	characters {
		INTEGER id
		TEXT(65535) name
		NUMERIC ATTK
		NUMERIC DEF
		NUMERIC HP
	}

	monsters {
		INTEGER id
		TEXT(65535) name
		NUMERIC ATTK
		NUMERIC DEF
		NUMERIC HP
		INTEGER id_dropables
	}

	wave_monsters {
		INTEGER id
		INTEGER id_wave
		INTEGER id_monster
	}

	waves {
		INTEGER id
		INTEGER start
		INTEGER end
		INTEGER id_monsters
	}

	difficutly {
		INTEGER id
		INTEGER lap
		NUMERIC health_multiplier
		NUMERIC attack_multiplier
		NUMERIC defense_multiplier
		NUMERIC item_mutiplier
	}

	rarities {
		INTEGER id
		TEXT(65535) name
		NUMERIC drop_rate
	}

	scores {
		INTEGER id
		TEXT(65535) player_name
		NUMERIC score
	}

	saves {
		INTEGER id
		TEXT(65535) player_name
		NUMERIC score
		INTEGER id_team
		INTEGER id_monsters
		INTEGER id_inventory
	}

	teams {
		INTEGER id
		INTEGER id_save
		INTEGER id_team_character
	}

	team_character {
		INTEGER id
		INTEGER id_team
		TEXT(65535) name
		NUMERIC HP
		INTEGER id_equipment
	}

	equipment {
		INTEGER id
		INTEGER id_team_character
		TEXT(65535) item_name
	}

	save_monsters {
		INTEGER id
		INTEGER id_save
		TEXT(65535) nom
		NUMERIC HP
	}

	inventory {
		INTEGER id
		INTEGER id_save
		INTEGER id_item
	}
```