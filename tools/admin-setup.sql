-- A2Z Prep admin page: run once in Supabase → SQL Editor, after auth-setup.sql.
-- Adds only new objects. It drops, deletes and changes no existing data, tables or policies.
--   1. admins       : who may open /admin/ (checked on the server, not in the page)
--   2. activity     : a small log of what signed-in students do (visits, mock tests, daily quiz)
--   3. admin_users(), admin_activity() : read-only functions that return data only to an admin

-- 1. Admins --------------------------------------------------------------
create table if not exists public.admins (
  user_id uuid primary key references auth.users(id) on delete cascade,
  added_at timestamptz not null default now()
);
alter table public.admins enable row level security;   -- no policies: nobody can read or change it through the site
revoke all on public.admins from anon, authenticated;

create or replace function public.is_admin()
returns boolean language sql stable security definer set search_path = ''
as $$ select exists (select 1 from public.admins a where a.user_id = auth.uid()) $$;
revoke all on function public.is_admin() from public, anon;
grant execute on function public.is_admin() to authenticated;

-- 2. Activity log --------------------------------------------------------
create table if not exists public.activity (
  id bigint generated always as identity primary key,
  user_id uuid not null default auth.uid() references auth.users(id) on delete cascade,
  kind text not null check (char_length(kind) between 1 and 20),
  path text check (char_length(path) <= 300),
  detail jsonb check (detail is null or pg_column_size(detail) <= 2000),
  created_at timestamptz not null default now()
);
create index if not exists activity_user_time on public.activity (user_id, created_at desc);
create index if not exists activity_time on public.activity (created_at desc);
alter table public.activity enable row level security;
-- A signed-in student can add rows for themselves only, and cannot read, change or delete any row.
drop policy if exists "insert own activity" on public.activity;   -- only the policy this file makes, so the file can be run again
create policy "insert own activity" on public.activity for insert to authenticated with check (auth.uid() = user_id);
revoke all on public.activity from anon;
revoke select, update, delete on public.activity from authenticated;
grant insert on public.activity to authenticated;

-- 3. Admin read functions -------------------------------------------------
create or replace function public.admin_users()
returns table (
  id uuid, email text, name text, phone text, provider text,
  signed_up timestamptz, last_sign_in timestamptz,
  progress_updated timestamptz, progress jsonb,
  events bigint, last_event timestamptz
)
language plpgsql stable security definer set search_path = ''
as $$
#variable_conflict use_column
begin
  if not public.is_admin() then
    raise exception 'not allowed' using errcode = '42501';
  end if;
  return query
  select u.id, u.email::text,
         coalesce(u.raw_user_meta_data->>'full_name', u.raw_user_meta_data->>'name')::text,
         coalesce(nullif(u.phone, ''), u.raw_user_meta_data->>'phone')::text,
         (u.raw_app_meta_data->>'provider')::text,
         u.created_at, u.last_sign_in_at,
         p.updated_at, p.data,
         coalesce(a.n, 0), a.last
  from auth.users u
  left join public.progress p on p.user_id = u.id
  left join (select x.user_id, count(*) as n, max(x.created_at) as last from public.activity x group by x.user_id) a on a.user_id = u.id
  order by greatest(u.last_sign_in_at, p.updated_at, a.last) desc nulls last;
end $$;
revoke all on function public.admin_users() from public, anon;
grant execute on function public.admin_users() to authenticated;

create or replace function public.admin_activity(p_user uuid default null, p_limit int default 500)
returns table (id bigint, user_id uuid, email text, kind text, path text, detail jsonb, created_at timestamptz)
language plpgsql stable security definer set search_path = ''
as $$
#variable_conflict use_column
begin
  if not public.is_admin() then
    raise exception 'not allowed' using errcode = '42501';
  end if;
  return query
  select x.id, x.user_id, u.email::text, x.kind, x.path, x.detail, x.created_at
  from public.activity x join auth.users u on u.id = x.user_id
  where p_user is null or x.user_id = p_user
  order by x.created_at desc
  limit least(greatest(coalesce(p_limit, 500), 1), 5000);
end $$;
revoke all on function public.admin_activity(uuid, int) from public, anon;
grant execute on function public.admin_activity(uuid, int) to authenticated;

-- 4. Make yourself the admin. Sign in to a2zprep.in with Google once first, then run this
--    with the Google email you sign in with in place of YOUR_EMAIL:
-- insert into public.admins (user_id) select id from auth.users where email = 'YOUR_EMAIL' on conflict do nothing;
