-- A2Z Prep mock test rank: run once in Supabase → SQL Editor, after auth-setup.sql and admin-setup.sql.
-- Adds one read-only function and one index to keep it quick. It creates no table, and changes or deletes no data and no policy.
-- mock_rank(test, score) tells a signed-in student how many OTHER signed-in students have finished the same
-- test and how many scored higher or the same. It returns three numbers and never a name, email or ID.
--   * Uses each student's first finished attempt, so repeat attempts do not crowd the list.
--   * Leaves out attempts under 5 minutes, which are only a look at the test.
-- To undo: drop function public.mock_rank(text, numeric);

create or replace function public.mock_rank(p_test text, p_score numeric)
returns table (others bigint, higher bigint, same bigint)
language sql stable security definer set search_path = ''
as $$
  with finished as (
    select distinct on (a.user_id) a.user_id,
           case when jsonb_typeof(a.detail->'score') = 'number' then (a.detail->>'score')::numeric end as score
    from public.activity a
    where auth.uid() is not null
      and a.user_id <> auth.uid()
      and a.kind = 'mock'
      and a.detail->>'id' = p_test
      and jsonb_typeof(a.detail->'score') = 'number'
      and jsonb_typeof(a.detail->'max') = 'number'
      and case when jsonb_typeof(a.detail->'secs') = 'number' then (a.detail->>'secs')::numeric >= 300 else false end
      and case when jsonb_typeof(a.detail->'score') = 'number' and jsonb_typeof(a.detail->'max') = 'number'
               then (a.detail->>'score')::numeric <= (a.detail->>'max')::numeric else false end
    order by a.user_id, a.created_at
  )
  select count(*), count(*) filter (where score > p_score), count(*) filter (where score = p_score) from finished
$$;
revoke all on function public.mock_rank(text, numeric) from public, anon;
grant execute on function public.mock_rank(text, numeric) to authenticated;
create index if not exists activity_mock_test on public.activity ((detail->>'id')) where kind = 'mock';
