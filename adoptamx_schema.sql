-- ============================================================
--  AdoptaMX — Esquema de Base de Datos
--  Basado en el Documento de Requisitos (IRQ-01, IRQ-02, IRQ-03)
--  Motor: MySQL / MariaDB
-- ============================================================

CREATE DATABASE IF NOT EXISTS adoptamx
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE adoptamx;

-- ------------------------------------------------------------
-- Tabla: Users  (Adoptantes)
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS Users (
    user_id       INT           NOT NULL AUTO_INCREMENT PRIMARY KEY,
    nombre        VARCHAR(100)  NOT NULL,
    paterno       VARCHAR(100)  NOT NULL,
    email         VARCHAR(150)  NOT NULL UNIQUE,
    password_hash VARCHAR(255)  NOT NULL,        -- Almacenar hash bcrypt en producción
    created_at    TIMESTAMP     NOT NULL DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- ------------------------------------------------------------
-- Tabla: RefugioUsers  (Administradores / Refugiantes)
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS RefugioUsers (
    id               INT          NOT NULL AUTO_INCREMENT PRIMARY KEY,
    nombre_org       VARCHAR(150) NOT NULL,
    email            VARCHAR(150) NOT NULL UNIQUE,
    numero_empleado  VARCHAR(50)  NOT NULL,
    password_hash    VARCHAR(255) NOT NULL,
    created_at       TIMESTAMP    NOT NULL DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- ------------------------------------------------------------
-- Tabla: Pets  (IRQ-01 — Ficha de Mascota)
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS Pets (
    pet_id               INT                              NOT NULL AUTO_INCREMENT PRIMARY KEY,
    nombre               VARCHAR(100)                     NOT NULL,
    especie              ENUM('Perro','Gato','Otro')       NOT NULL,
    raza                 VARCHAR(100)                     NOT NULL DEFAULT '',
    genero               ENUM('M','F')                    NOT NULL,
    edad_anios           DECIMAL(4,1)                     NOT NULL DEFAULT 0,
    tamanio              ENUM('P','M','G')                NOT NULL,   -- Pequeño / Mediano / Grande
    nivel_socializacion  TINYINT UNSIGNED                 NOT NULL DEFAULT 3 CHECK (nivel_socializacion BETWEEN 1 AND 5),
    nivel_independencia  TINYINT UNSIGNED                 NOT NULL DEFAULT 3 CHECK (nivel_independencia BETWEEN 1 AND 5),
    descripcion          TEXT,
    main_image_url       VARCHAR(500)                     NOT NULL DEFAULT '',
    estatus              ENUM('Disponible','Adoptado')     NOT NULL DEFAULT 'Disponible',
    created_at           TIMESTAMP                        NOT NULL DEFAULT CURRENT_TIMESTAMP,
    -- Relación opcional con el refugio que lo publica
    refugio_id           INT                              NULL,
    FOREIGN KEY (refugio_id) REFERENCES RefugioUsers(id) ON DELETE SET NULL
) ENGINE=InnoDB;

-- ------------------------------------------------------------
-- Tabla: Solicitudes  (IRQ-02 — Solicitud de Adopción)
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS Solicitudes (
    solicitud_id     INT          NOT NULL AUTO_INCREMENT PRIMARY KEY,
    nombre_completo  VARCHAR(200) NOT NULL,
    telefono         VARCHAR(20)  NOT NULL,
    correo           VARCHAR(150) NOT NULL,
    pet_id           INT          NOT NULL,
    fecha_solicitud  DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (pet_id) REFERENCES Pets(pet_id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- ------------------------------------------------------------
-- Tabla: Logs  (IRQ-03 — Log de Auditoría)
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS Logs (
    log_id      INT                                      NOT NULL AUTO_INCREMENT PRIMARY KEY,
    tipo_evento ENUM('Login','Alta','Baja','Solicitud','Edicion')  NOT NULL,
    descripcion TEXT                                     NOT NULL,
    fecha_hora  TIMESTAMP                                NOT NULL DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- ============================================================
--  Datos de ejemplo para pruebas
-- ============================================================

-- Refugio de prueba
INSERT INTO RefugioUsers (nombre_org, email, numero_empleado, password_hash)
VALUES ('Refugio Patitas MX', 'admin@patitas.mx', 'EMP-001', '123456');

-- Usuario adoptante de prueba
INSERT INTO Users (nombre, paterno, email, password_hash)
VALUES ('Juan', 'Pérez', 'juan@test.com', '123456');

-- Mascotas de prueba
INSERT INTO Pets (nombre, especie, raza, genero, edad_anios, tamanio,
                  nivel_socializacion, nivel_independencia,
                  descripcion, main_image_url, estatus)
VALUES
  ('Max',    'Perro', 'Labrador Retriever', 'M', 2.0, 'G', 5, 2,
   'Max es un perro muy cariñoso y juguetón. Le encanta correr y jugar con niños.',
   'assets/dog1.png', 'Disponible'),

  ('Luna',   'Gato',  'Siamés',             'F', 1.5, 'P', 3, 4,
   'Luna es independiente pero muy curiosa. Perfecta para apartamentos.',
   'assets/cat1.jpg', 'Disponible'),

  ('Bruno',  'Perro', 'Bulldog Francés',    'M', 4.0, 'M', 4, 3,
   'Bruno es tranquilo y cariñoso. Ideal para familias con poco espacio.',
   'assets/dog2.jpg', 'Disponible'),

  ('Mochi',  'Gato',  'Angora',             'F', 0.5, 'P', 4, 3,
   'Mochi es una gatita bebé llena de energía. Necesita atención y juego diario.',
   'assets/cat2.png', 'Disponible'),

  ('Rocky',  'Perro', 'Pastor Alemán',      'M', 3.0, 'G', 5, 2,
   'Rocky es inteligente y obediente. Ha recibido entrenamiento básico.',
   'assets/dog3.jpg', 'Disponible');
