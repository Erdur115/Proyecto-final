BEGIN TRANSACTION;
CREATE TABLE "Reservas" (
	id INTEGER NOT NULL, 
	nombre VARCHAR(50) NOT NULL, 
	fecha DATE NOT NULL, 
	hora TIME NOT NULL, 
	cantidad INTEGER NOT NULL, 
	sala VARCHAR(50) NOT NULL, 
	PRIMARY KEY (id)
);
INSERT INTO "Reservas" VALUES(1,'eduardo','2026-11-28','12:22:00.000000',1,'Sala de Estudio Individual (Cubículo A)');
INSERT INTO "Reservas" VALUES(2,'adrian','2026-11-28','14:46:00.000000',3,'Sala de Estudio en Grupo Pequeño (Sala B)');
INSERT INTO "Reservas" VALUES(3,'Jon','2026-11-28','14:44:00.000000',3,'Sala de Estudio en Grupo Pequeño (Sala B)');
INSERT INTO "Reservas" VALUES(4,'jon','2026-11-28','02:44:00.000000',3,'Sala de Estudio en Grupo Pequeño (Sala B)');
COMMIT;
