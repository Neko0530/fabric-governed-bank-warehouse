-- Run in the Fabric Warehouse (wh_bank). The CSVs were loaded to the lakehouse lh_bank first.
CREATE TABLE dbo.branches     AS SELECT * FROM lh_bank.dbo.branches;
CREATE TABLE dbo.customers    AS SELECT * FROM lh_bank.dbo.customers;
CREATE TABLE dbo.accounts     AS SELECT * FROM lh_bank.dbo.accounts;
CREATE TABLE dbo.transactions AS SELECT * FROM lh_bank.dbo.transactions;
CREATE TABLE dbo.employees    AS SELECT * FROM lh_bank.dbo.employees;
