USE world;

SHOW TABLES;

SHOW COLUMNS FROM city;

SELECT Name
FROM City
WHERE Name LIKE "Sor%";

SELECT city.Name, city.Population,
country.Name
FROM city, country
WHERE city.Name LIKE 'Sor%' AND city.CountryCode = country.Code;