create table if not exists flags (
  id serial primary key,
  flag_name text unique not null,
  flag_value text not null
);

insert into flags (flag_name, flag_value) values
('user_flag', 'CCJ{mass_assignment_unlocked_admin_command_center}'),
('root_flag', 'CCJ{v2x_root_broadcast_control_acquired}')
on conflict do nothing;
