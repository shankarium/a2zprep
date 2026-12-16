-- A2Z Prep: run once in Supabase → SQL Editor, after auth-setup.sql (and admin-setup.sql if you use it).
-- Lets a signed-in student delete their own account from https://www.a2zprep.in/delete-account/ (Google Play requires this).
-- Deleting the auth user also deletes their saved progress and activity rows, because both tables use "on delete cascade".
create or replace function public.delete_my_account()
returns void
language plpgsql
security definer
set search_path = ''
as $$
begin
  if auth.uid() is null then
    raise exception 'not signed in';
  end if;
  delete from public.progress where user_id = auth.uid();
  if to_regclass('public.activity') is not null then
    execute 'delete from public.activity where user_id = $1' using auth.uid();
  end if;
  if to_regclass('public.admins') is not null then
    execute 'delete from public.admins where user_id = $1' using auth.uid();
  end if;
  delete from auth.users where id = auth.uid();
end;
$$;
revoke all on function public.delete_my_account() from public, anon;
grant execute on function public.delete_my_account() to authenticated;
