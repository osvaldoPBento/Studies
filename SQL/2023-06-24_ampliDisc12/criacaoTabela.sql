create table if not exists tb_continentes (
		nome_continente char[m][not null|null] [default valor] [auto_increment] [primary key]
);
insert into tb_continentes (nome_continente) values ('Oceania');
select * from tb_continente;
select max(cod_continente) from tb_continente;
alter table tb_continente auto_increment = 90;
