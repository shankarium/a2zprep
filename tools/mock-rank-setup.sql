-- A2Z Prep: rank and percentile after each mock test. Run once in Supabase → SQL Editor.
-- Stores one score per signed-in user per mock (their first attempt), and gives anyone
-- their rank and percentile among those scores without exposing anyone else's data.

create table if not exists public.mock_scores (
  mock_id    text        not null,
  user_id    uuid        not null references auth.users(id) on delete cascade,
  score      numeric     not null,
  max_score  numeric     not null,
  created_at timestamptz not null default now(),
  primary key (mock_id, user_id),
  check (max_score > 0 and score <= max_score and score >= -max_score)
);
create index if not exists mock_scores_mock_score on public.mock_scores (mock_id, score);
alter table public.mock_scores enable row level security;
-- A user may add only their own first score and read only their own rows. No updates or deletes.
create policy "insert own score" on public.mock_scores for insert with check (auth.uid() = user_id);
create policy "read own scores"  on public.mock_scores for select using (auth.uid() = user_id);

-- Rank and percentile for a score on one mock. Returns counts only, never other users' rows.
create or replace function public.mock_rank(p_mock text, p_score numeric)
returns table (takers bigint, above bigint, below bigint)
language sql stable security definer set search_path = public as $$
  select count(*), count(*) filter (where score > p_score), count(*) filter (where score < p_score)
  from public.mock_scores where mock_id = p_mock;
$$;
revoke all on function public.mock_rank(text, numeric) from public;
grant execute on function public.mock_rank(text, numeric) to anon, authenticated;
