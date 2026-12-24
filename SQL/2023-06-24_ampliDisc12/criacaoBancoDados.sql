create database if not exists db_mundo;
default charset = utf8mb4;
default collate = utf8mb4_general_ci;
show databases;
alter database mundo charset = latin1;
drop database if exists db_mundo;
use db_mundo;
select database();
show tables;
create table if not exists tb_continente (
	cod_continente smallint auto_increment primary key,
	nome_continente varchar(12) not null
	);