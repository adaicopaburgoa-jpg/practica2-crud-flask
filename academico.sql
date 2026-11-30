-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1
-- Tiempo de generación: 30-11-2026 a las 02:53:04
-- Versión del servidor: 10.4.32-MariaDB
-- Versión de PHP: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `academico`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `carreras`
--

CREATE TABLE `carreras` (
  `id` int(11) NOT NULL,
  `nombre` varchar(100) NOT NULL,
  `descripcion` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `carreras`
--

INSERT INTO `carreras` (`id`, `nombre`, `descripcion`) VALUES
(1, 'Informática', 'Desarrollo de software, inteligencia artificial, redes y ciencias de la computación.'),
(2, 'Matemática', 'Análisis matemático, estadística aplicada, álgebra abstracta y modelado.'),
(3, 'Física', 'Física teórica, experimental, astrofísica y ciencias de materiales.');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `estudiantes`
--

CREATE TABLE `estudiantes` (
  `id` int(11) NOT NULL,
  `nombre` varchar(80) NOT NULL,
  `apellido` varchar(80) NOT NULL,
  `correo` varchar(120) NOT NULL,
  `carrera_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `estudiantes`
--

INSERT INTO `estudiantes` (`id`, `nombre`, `apellido`, `correo`, `carrera_id`) VALUES
(1, 'Carlos', 'Mamani Quispe', 'cmamani@umsa.bo', 1),
(2, 'Valeria', 'Condori Flores', 'vcondori@umsa.bo', 1),
(3, 'Diego', 'Choquehuanca Pérez', 'dchoquehuanca@umsa.bo', 1),
(4, 'Sofía', 'Vargas Mendoza', 'svargas@umsa.bo', 1),
(5, 'Mateo', 'Apaza Huanca', 'mapaza@umsa.bo', 1),
(6, 'Camila', 'Rojas Gutiérrez', 'crojas@umsa.bo', 1),
(7, 'Alejandro', 'Ticona Velasco', 'aticonav@umsa.bo', 1),
(8, 'Lucía', 'Paredes Salazar', 'lparedes@umsa.bo', 1),
(9, 'Andrés', 'Fernández Lima', 'afernandez@umsa.bo', 1),
(10, 'Gabriela', 'Quispe Morales', 'gquispe@umsa.bo', 2),
(11, 'Sebastián', 'Nina Torrez', 'snina@umsa.bo', 2),
(12, 'Mariana', 'Cárdenas Pinto', 'mcardenas@umsa.bo', 2),
(13, 'Javier', 'Aliaga Castro', 'jaliaga@umsa.bo', 2),
(14, 'Paola', 'Mendoza Silva', 'pmendoza@umsa.bo', 2),
(15, 'Fernando', 'Loza Aramayo', 'floza@umsa.bo', 2);

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `carreras`
--
ALTER TABLE `carreras`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `nombre` (`nombre`);

--
-- Indices de la tabla `estudiantes`
--
ALTER TABLE `estudiantes`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `correo` (`correo`),
  ADD KEY `fk_estudiante_carrera` (`carrera_id`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `carreras`
--
ALTER TABLE `carreras`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT de la tabla `estudiantes`
--
ALTER TABLE `estudiantes`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=16;

--
-- Restricciones para tablas volcadas
--

--
-- Filtros para la tabla `estudiantes`
--
ALTER TABLE `estudiantes`
  ADD CONSTRAINT `fk_estudiante_carrera` FOREIGN KEY (`carrera_id`) REFERENCES `carreras` (`id`) ON UPDATE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
