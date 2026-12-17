-- Verdant initial schema.
-- Watering status, heatmap states and streaks are COMPUTED by the API, never stored.

-- ── Types ────────────────────────────────────────────────────────────────────
create type public.plant_environment as enum ('indoor', 'outdoor');
create type public.plant_difficulty as enum ('easy', 'medium', 'hard');

-- ── Profiles (1:1 with auth.users) ───────────────────────────────────────────
create table public.profiles (
  id            uuid primary key references auth.users (id) on delete cascade,
  display_name  text,
  country       text,
  city          text,
  lat           double precision check (lat between -90 and 90),
  lon           double precision check (lon between -180 and 180),
  timezone      text,
  created_at    timestamptz not null default now()
);

-- ── Scans (one identify run; source for "Add to My Plants" and regenerate) ──
create table public.scans (
  id           uuid primary key default gen_random_uuid(),
  user_id      uuid not null default auth.uid() references auth.users (id) on delete cascade,
  photo_path   text not null,
  environment  public.plant_environment not null,
  country      text,
  city         text,
  lat          double precision,
  lon          double precision,
  result       jsonb,
  created_at   timestamptz not null default now()
);

-- ── Plants ───────────────────────────────────────────────────────────────────
create table public.plants (
  id                      uuid primary key default gen_random_uuid(),
  user_id                 uuid not null default auth.uid() references auth.users (id) on delete cascade,
  scan_id                 uuid references public.scans (id) on delete set null,
  common_name             text not null,
  scientific_name         text,
  plant_type              text,
  difficulty              public.plant_difficulty not null default 'easy',
  environment             public.plant_environment not null default 'indoor',
  room                    text,
  photo_path              text,
  accent                  text not null default 'green'
                            check (accent in ('yellow', 'sky', 'pink', 'lilac', 'green')),
  watering_interval_days  int not null check (watering_interval_days > 0),
  light                   text,
  care_plan               text,
  climate_fit_score       smallint check (climate_fit_score between 0 and 10),
  climate_fit_note        text,
  created_at              timestamptz not null default now(),
  archived_at             timestamptz
);
create index plants_user_id_idx on public.plants (user_id) where archived_at is null;

-- ── Waterings ("I watered it" log) ───────────────────────────────────────────
create table public.waterings (
  id          uuid primary key default gen_random_uuid(),
  plant_id    uuid not null references public.plants (id) on delete cascade,
  user_id     uuid not null default auth.uid() references auth.users (id) on delete cascade,
  watered_at  timestamptz not null default now(),
  created_at  timestamptz not null default now()
);
create index waterings_plant_watered_idx on public.waterings (plant_id, watered_at desc);

-- ── Reminders (one per plant) ────────────────────────────────────────────────
create table public.reminders (
  id                  uuid primary key default gen_random_uuid(),
  plant_id            uuid not null unique references public.plants (id) on delete cascade,
  user_id             uuid not null default auth.uid() references auth.users (id) on delete cascade,
  time                time not null default '08:00',
  interval_days       int not null check (interval_days > 0),
  adjust_for_weather  boolean not null default true,
  enabled             boolean not null default true,
  updated_at          timestamptz not null default now()
);

-- ── Row Level Security: users only see their own rows ────────────────────────
alter table public.profiles  enable row level security;
alter table public.scans     enable row level security;
alter table public.plants    enable row level security;
alter table public.waterings enable row level security;
alter table public.reminders enable row level security;

create policy "own profile" on public.profiles
  for all to authenticated
  using (id = (select auth.uid())) with check (id = (select auth.uid()));

create policy "own scans" on public.scans
  for all to authenticated
  using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));

create policy "own plants" on public.plants
  for all to authenticated
  using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));

-- Child rows must also point at a plant the user owns.
create policy "own waterings" on public.waterings
  for all to authenticated
  using (user_id = (select auth.uid()))
  with check (
    user_id = (select auth.uid())
    and exists (select 1 from public.plants p where p.id = plant_id and p.user_id = (select auth.uid()))
  );

create policy "own reminders" on public.reminders
  for all to authenticated
  using (user_id = (select auth.uid()))
  with check (
    user_id = (select auth.uid())
    and exists (select 1 from public.plants p where p.id = plant_id and p.user_id = (select auth.uid()))
  );

-- ── Create a profile row on sign-up ──────────────────────────────────────────
create function public.handle_new_user()
returns trigger
language plpgsql
security definer set search_path = ''
as $$
begin
  insert into public.profiles (id) values (new.id);
  return new;
end;
$$;

create trigger on_auth_user_created
  after insert on auth.users
  for each row execute function public.handle_new_user();

-- ── Storage: private photo bucket, files under "{user_id}/..." ──────────────
insert into storage.buckets (id, name, public)
values ('plant-photos', 'plant-photos', false)
on conflict (id) do nothing;

create policy "own photos" on storage.objects
  for all to authenticated
  using (bucket_id = 'plant-photos' and (storage.foldername(name))[1] = (select auth.uid())::text)
  with check (bucket_id = 'plant-photos' and (storage.foldername(name))[1] = (select auth.uid())::text);
