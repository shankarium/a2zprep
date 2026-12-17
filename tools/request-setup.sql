-- A2Z Prep request form: run once in Supabase → SQL Editor, after admin-setup.sql.
-- Adds only new objects. It drops, deletes and changes no existing data, tables or policies.
--   1. requests         : what visitors ask for on /request/ (no name, email or account is stored)
--   2. a rate limit     : at most 20 requests a minute across the whole site, to stop floods
--   3. admin_requests() : read-only function that returns requests only to an admin (see admin-setup.sql)

-- 1. Requests --------------------------------------------------------------
create table if not exists public.requests (
  id bigint generated always as identity primary key,
  exam  text check (char_length(exam)  <= 80),
  other text check (char_length(other) <= 80),
  wants text[] not null default '{}' check (wants <@ array['Study material', 'More practice questions', 'A mock test', 'Notes in Tamil',
                                                           'Notes in Hindi', 'Exam guide or eligibility', 'A correction']::text[]),
  note  text check (char_length(note)  <= 400),
  page  text check (char_length(page)  <= 300 and page like 'https://www.a2zprep.in/%'),
  created_at timestamptz not null default now(),
  constraint request_not_empty check (coalesce(exam, '') <> '' or coalesce(other, '') <> '' or coalesce(note, '') <> '')
);
create index if not exists requests_time on public.requests (created_at desc);
alter table public.requests enable row level security;
-- Anyone, signed in or not, can add a request. Nobody can read, change or delete one through the site.
drop policy if exists "anyone can send a request" on public.requests;   -- only the policy this file makes, so the file can be run again
create policy "anyone can send a request" on public.requests for insert to anon, authenticated with check (true);
revoke all on public.requests from anon, authenticated;
grant insert (exam, other, wants, note, page) on public.requests to anon, authenticated;

-- 2. Rate limit ----------------------------------------------------------------
create or replace function public.requests_rate_limit()
returns trigger language plpgsql security definer set search_path = ''
as $$
begin
  if (select count(*) from public.requests r where r.created_at > now() - interval '1 minute') >= 20 then
    raise exception 'too many requests, try again in a minute' using errcode = '54000';
  end if;
  return new;
end $$;
revoke all on function public.requests_rate_limit() from public, anon, authenticated;
drop trigger if exists requests_rate_limit on public.requests;
create trigger requests_rate_limit before insert on public.requests for each row execute function public.requests_rate_limit();

-- 3. Admin read function ------------------------------------------------------
create or replace function public.admin_requests(p_limit int default 500)
returns table (id bigint, exam text, other text, wants text[], note text, page text, created_at timestamptz)
language plpgsql stable security definer set search_path = ''
as $$
#variable_conflict use_column
begin
  if not public.is_admin() then
    raise exception 'not allowed' using errcode = '42501';
  end if;
  return query
  select r.id, r.exam, r.other, r.wants, r.note, r.page, r.created_at
  from public.requests r
  order by r.created_at desc
  limit least(greatest(coalesce(p_limit, 500), 1), 5000);
end $$;
revoke all on function public.admin_requests(int) from public, anon;
grant execute on function public.admin_requests(int) to authenticated;
