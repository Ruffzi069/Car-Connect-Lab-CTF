create table if not exists drivers (
  id serial primary key,
  username text unique not null,
  password text not null,
  vehicle_id text not null,
  role text not null default 'driver',
  is_admin boolean not null default false,
  bypass_2fa boolean not null default false
);

create table if not exists vehicles (
  id serial primary key,
  vehicle_id text unique not null,
  owner_username text not null,
  fleet_mode boolean not null default true,
  driver_token text not null
);

create table if not exists v2x_keys (
  id serial primary key,
  key_id text unique not null,
  owner text not null,
  trust text not null,
  private_key text
);

insert into drivers (username, password, vehicle_id, role, is_admin, bypass_2fa) values
('alex.driver', 'roadtrip', 'VH-0420', 'driver', false, false),
('ceo.driver', 'autonomy', 'VH-0001', 'executive', false, false),
('fleet.ops', 'telemetry', 'VH-0099', 'fleet_manager', false, false)
on conflict do nothing;

insert into vehicles (vehicle_id, owner_username, fleet_mode, driver_token) values
('VH-0420', 'alex.driver', true, 'driver_token_vh0420'),
('VH-0001', 'ceo.driver', true, 'ceo_driver_token_vh0001'),
('VH-0099', 'fleet.ops', true, 'fleetops_token_vh0099')
on conflict do nothing;
