create table vendedor (
	id integer PRIMARY KEY AUTOINCREMENT,
	nombres varchar (35) not null,
	apellidos varchar (50) not null,
	genero varchar (1) not null,
	celular varchar (10) not null,
	direccion varchar(150) not null,
	carnet varchar(150) not null,
	garante_personal varchar(150) 
);

create table cliente(
	id integer PRIMARY KEY AUTOINCREMENT,
	nombres varchar (35) not null,
	apellidos varchar (50) not null,
	genero varchar (1) not null,
	celular varchar (10) not null,
	direccion varchar(150) not null,
	carnet varchar(9) not null, 
);

create table proveedor (
	id integer PRIMARY KEY AUTOINCREMENT,
	nombre varchar(50) not null,
	direccion varchar(150) not null,
	celular varchar(10) not null,
	email varchar(30) not null
);

create table moto(
	id integer PRIMARY KEY AUTOINCREMENT,
	marca varchar (30) not null,
	modelo varchar (30) not null,
	color varchar (20) not null,
	tipo_motor varchar(50) not null,
	estado varchar (7) not null,
	precio integer not null
);

create table venta(
	id integer PRIMARY KEY AUTOINCREMENT,
	tipo_pago varchar(1) not null,
	chasis varchar (30) not null,
	fecha_venta date not null,
	precio integer not null,
	--numero varchar (8) not null,
	moto_id integer not null,
	vendedor_id integer not null,
	cliente_id integer not null,
	foreign key(moto_id) references moto(id),
	foreign key(vendedor_id) references vendedor(id),
	foreign key(cliente_id) references cliente(id)
);

create table nota_proveedor (
	id integer PRIMARY KEY AUTOINCREMENT,
	fecha_pedido date not null,
	fecha_entrega date,
	estado varchar(1) not null,
	proveedor_id integer not null,
	foreign key(proveedor_id) references proveedor(id)
);

create table detalle(
	id integer PRIMARY KEY AUTOINCREMENT,
	cantidad integer not null,
	precio_unitario integer not null,  
	precio_total integer not null,
	moto_id integer not null,
	nota_proveedor_id integer not null,
	foreign key (moto_id) references moto(id),
	foreign key (nota_proveedor_id) references nota_proveedor(id)
);

create table inventario(
	id integer PRIMARY KEY AUTOINCREMENT,
	cantidad integer not null,
	fecha_registro date not null,
	moto_id integer not null,
	foreign key(moto_id) references moto(id)
);

create table recibo (
	id integer PRIMARY KEY AUTOINCREMENT,
	fecha date not null,
	monto_total integer not null,
	venta_id integer not null,
	foreign key(venta_id) references venta(id)
);
