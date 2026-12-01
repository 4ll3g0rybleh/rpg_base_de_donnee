CREATE TABLE IF NOT EXISTS "items_effects" (
	"id" INTEGER NOT NULL,
	"id_item" INTEGER,
	"stat" TEXT,
	"value" NUMERIC,
	PRIMARY KEY("id"),
	FOREIGN KEY ("id") REFERENCES "items"("id_effects")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "dropable_items" (
	"id" INTEGER NOT NULL,
	"id_monster" INTEGER,
	"id_item" INTEGER,
	PRIMARY KEY("id"),
	FOREIGN KEY ("id") REFERENCES "monsters"("id_dropables")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "items" (
	"id" INTEGER NOT NULL,
	"name" TEXT,
	"item_type" TEXT,
	"rarity" TEXT,
	"id_effects" INTEGER,
	"consumable" BOOLEAN,
	PRIMARY KEY("id"),
	FOREIGN KEY ("id") REFERENCES "dropable_items"("id_item")
	ON UPDATE NO ACTION ON DELETE NO ACTION,
	FOREIGN KEY ("id") REFERENCES "items_effects"("id_item")
	ON UPDATE NO ACTION ON DELETE NO ACTION,
	FOREIGN KEY ("id") REFERENCES "inventory"("id_item")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "characters" (
	"id" INTEGER NOT NULL,
	"name" TEXT,
	"ATTK" NUMERIC,
	"DEF" NUMERIC,
	"HP" NUMERIC,
	PRIMARY KEY("id")
);

CREATE TABLE IF NOT EXISTS "monsters" (
	"id" INTEGER NOT NULL,
	"name" TEXT,
	"ATTK" NUMERIC,
	"DEF" NUMERIC,
	"HP" NUMERIC,
	"id_dropables" INTEGER,
	PRIMARY KEY("id"),
	FOREIGN KEY ("id") REFERENCES "dropable_items"("id_monster")
	ON UPDATE NO ACTION ON DELETE NO ACTION,
	FOREIGN KEY ("id") REFERENCES "wave_monsters"("id_monster")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "wave_monsters" (
	"id" INTEGER NOT NULL,
	"id_wave" INTEGER,
	"id_monster" INTEGER,
	PRIMARY KEY("id")
);

CREATE TABLE IF NOT EXISTS "waves" (
	"id" INTEGER NOT NULL,
	"start" INTEGER,
	"end" INTEGER,
	"id_monsters" INTEGER,
	PRIMARY KEY("id"),
	FOREIGN KEY ("id") REFERENCES "wave_monsters"("id_wave")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "difficutly" (
	"id" INTEGER NOT NULL,
	"lap" INTEGER,
	"health_multiplier" NUMERIC,
	"attack_multiplier" NUMERIC,
	"defense_multiplier" NUMERIC,
	"item_mutiplier" NUMERIC,
	PRIMARY KEY("id")
);

CREATE TABLE IF NOT EXISTS "rarities" (
	"id" INTEGER NOT NULL,
	"name" TEXT,
	"drop_rate" NUMERIC,
	PRIMARY KEY("id")
);

CREATE TABLE IF NOT EXISTS "scores" (
	"id" INTEGER NOT NULL,
	"player_name" TEXT,
	"score" NUMERIC,
	PRIMARY KEY("id")
);

CREATE TABLE IF NOT EXISTS "saves" (
	"id" INTEGER NOT NULL,
	"player_name" TEXT,
	"score" NUMERIC,
	"id_team" INTEGER,
	"id_monsters" INTEGER,
	"id_inventory" INTEGER,
	PRIMARY KEY("id"),
	FOREIGN KEY ("id") REFERENCES "teams"("id_save")
	ON UPDATE NO ACTION ON DELETE NO ACTION,
	FOREIGN KEY ("id_team") REFERENCES "teams"("id")
	ON UPDATE NO ACTION ON DELETE NO ACTION,
	FOREIGN KEY ("id") REFERENCES "save_monsters"("id_save")
	ON UPDATE NO ACTION ON DELETE NO ACTION,
	FOREIGN KEY ("id_monsters") REFERENCES "save_monsters"("id")
	ON UPDATE NO ACTION ON DELETE NO ACTION,
	FOREIGN KEY ("id") REFERENCES "inventory"("id_save")
	ON UPDATE NO ACTION ON DELETE NO ACTION,
	FOREIGN KEY ("id_inventory") REFERENCES "inventory"("id")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "teams" (
	"id" INTEGER NOT NULL,
	"id_save" INTEGER,
	"id_team_character" INTEGER,
	PRIMARY KEY("id"),
	FOREIGN KEY ("id_team_character") REFERENCES "team_character"("id")
	ON UPDATE NO ACTION ON DELETE NO ACTION,
	FOREIGN KEY ("id") REFERENCES "team_character"("id_team")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "team_character" (
	"id" INTEGER NOT NULL,
	"id_team" INTEGER,
	"name" TEXT,
	"HP" NUMERIC,
	"id_equipment" INTEGER,
	PRIMARY KEY("id"),
	FOREIGN KEY ("id") REFERENCES "equipment"("id_team_character")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "equipment" (
	"id" INTEGER NOT NULL,
	"id_team_character" INTEGER,
	"item_name" TEXT,
	PRIMARY KEY("id"),
	FOREIGN KEY ("id") REFERENCES "team_character"("id_equipment")
	ON UPDATE NO ACTION ON DELETE NO ACTION,
	FOREIGN KEY ("item_name") REFERENCES "items"("name")
	ON UPDATE NO ACTION ON DELETE NO ACTION
);

CREATE TABLE IF NOT EXISTS "save_monsters" (
	"id" INTEGER NOT NULL,
	"id_save" INTEGER,
	"nom" TEXT,
	"HP" NUMERIC,
	PRIMARY KEY("id")
);

CREATE TABLE IF NOT EXISTS "inventory" (
	"id" INTEGER NOT NULL,
	"id_save" INTEGER,
	"id_item" INTEGER,
	PRIMARY KEY("id")
);
