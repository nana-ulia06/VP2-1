use master;
go

create database Пропуски;

use Пропуски;
go

create table Пропуск (
discipline nvarchar(50), 
date date)

drop table Пропуск;