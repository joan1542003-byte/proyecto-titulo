-- Presentación del examen: los textos y el guion que el autor cambia desde la página (8 de diciembre de 2026).
-- Va en el proyecto de Supabase de Repaso Relevo, repaso-relevo (vogqmiuhlgcajhhzvrws), y usa sus mismas claves
-- (tabla repaso_claves, con la huella SHA-256 de cada clave). No tiene relación con la app ni con la prueba.
-- Nadie lee ni escribe las tablas directo: solo las cuatro funciones de abajo, y solo con una clave registrada.
-- Se guarda solo lo que cambió, como {"t": {texto: {h, t}}, "n": {guion: {h, t}}}: h es el texto nuevo (null si
-- volvió al original) y t la hora del cambio en milisegundos. Cada vez que se guarda, la versión anterior pasa al
-- historial (las últimas 200), para poder volver atrás. Se corre una vez en el editor SQL de Supabase.

create table if not exists public.presentacion_cambios (
  huella text primary key references public.repaso_claves (huella) on delete cascade,
  datos jsonb not null,
  actualizado timestamptz not null default now()
);

create table if not exists public.presentacion_historial (
  id bigint generated always as identity primary key,
  huella text not null references public.repaso_claves (huella) on delete cascade,
  datos jsonb not null,
  guardado timestamptz not null default now()
);
create index if not exists presentacion_historial_huella on public.presentacion_historial (huella, id desc);

alter table public.presentacion_cambios enable row level security;
alter table public.presentacion_historial enable row level security;
revoke all on table public.presentacion_cambios from anon, authenticated;
revoke all on table public.presentacion_historial from anon, authenticated;

-- Devuelve {datos, actualizado}, o null si todavía no hay cambios.
create or replace function public.presentacion_leer(clave text)
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
declare
  h text := encode(sha256(convert_to(coalesce(clave, ''), 'UTF8')), 'hex');
  r jsonb;
begin
  if not exists (select 1 from public.repaso_claves k where k.huella = h and (k.vence is null or k.vence > now())) then
    raise exception 'Clave no registrada' using errcode = '28000';
  end if;
  select jsonb_build_object('datos', c.datos, 'actualizado', c.actualizado) into r from public.presentacion_cambios c where c.huella = h;
  return r;
end;
$$;

-- Guarda los cambios y pasa la versión anterior al historial.
create or replace function public.presentacion_guardar(clave text, datos jsonb)
returns timestamptz
language plpgsql
security definer
set search_path = ''
as $$
declare
  h text := encode(sha256(convert_to(coalesce(clave, ''), 'UTF8')), 'hex');
  antes jsonb;
  t timestamptz;
begin
  if not exists (select 1 from public.repaso_claves k where k.huella = h and (k.vence is null or k.vence > now())) then
    raise exception 'Clave no registrada' using errcode = '28000';
  end if;
  if datos is null or jsonb_typeof(datos) <> 'object' or jsonb_typeof(datos -> 't') is distinct from 'object'
     or jsonb_typeof(datos -> 'n') is distinct from 'object' or pg_column_size(datos) > 400000 then
    raise exception 'Cambios no válidos' using errcode = '22023';
  end if;
  select c.datos into antes from public.presentacion_cambios c where c.huella = h;
  if antes is not null and antes = datos then
    select c.actualizado into t from public.presentacion_cambios c where c.huella = h;
    return t;
  end if;
  if antes is not null then
    insert into public.presentacion_historial (huella, datos) values (h, antes);
    delete from public.presentacion_historial x where x.huella = h
      and x.id not in (select y.id from public.presentacion_historial y where y.huella = h order by y.id desc limit 200);
  end if;
  insert into public.presentacion_cambios (huella, datos, actualizado) values (h, datos, now())
  on conflict (huella) do update set datos = excluded.datos, actualizado = now()
  returning actualizado into t;
  return t;
end;
$$;

-- Las últimas 30 versiones anteriores: cuándo se guardaron y cuántos textos cambiados tenían.
create or replace function public.presentacion_versiones(clave text)
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
declare
  h text := encode(sha256(convert_to(coalesce(clave, ''), 'UTF8')), 'hex');
  r jsonb;
begin
  if not exists (select 1 from public.repaso_claves k where k.huella = h and (k.vence is null or k.vence > now())) then
    raise exception 'Clave no registrada' using errcode = '28000';
  end if;
  select coalesce(jsonb_agg(v order by (v ->> 'id')::bigint desc), '[]'::jsonb) into r from (
    select jsonb_build_object('id', x.id, 'guardado', x.guardado,
      'cambios', (select count(*) from jsonb_each(x.datos -> 't') e where jsonb_typeof(e.value -> 'h') = 'string')
               + (select count(*) from jsonb_each(x.datos -> 'n') e where jsonb_typeof(e.value -> 'h') = 'string')) as v
    from public.presentacion_historial x where x.huella = h order by x.id desc limit 30
  ) s;
  return r;
end;
$$;

-- Una versión anterior completa, para volver a ella desde la página.
create or replace function public.presentacion_version(clave text, id bigint)
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
declare
  h text := encode(sha256(convert_to(coalesce(clave, ''), 'UTF8')), 'hex');
  r jsonb;
begin
  if not exists (select 1 from public.repaso_claves k where k.huella = h and (k.vence is null or k.vence > now())) then
    raise exception 'Clave no registrada' using errcode = '28000';
  end if;
  select x.datos into r from public.presentacion_historial x where x.huella = h and x.id = presentacion_version.id;
  return r;
end;
$$;

revoke all on function public.presentacion_leer(text) from public;
revoke all on function public.presentacion_guardar(text, jsonb) from public;
revoke all on function public.presentacion_versiones(text) from public;
revoke all on function public.presentacion_version(text, bigint) from public;
grant execute on function public.presentacion_leer(text) to anon, authenticated;
grant execute on function public.presentacion_guardar(text, jsonb) to anon, authenticated;
grant execute on function public.presentacion_versiones(text) to anon, authenticated;
grant execute on function public.presentacion_version(text, bigint) to anon, authenticated;

-- Para borrar todos los cambios (la presentación vuelve a su texto original en todos los equipos al recargar):
--   delete from public.presentacion_cambios; delete from public.presentacion_historial;
--   y en cada navegador usado, el botón Versiones → Quitar todos los cambios.
-- Para quitarlo del servidor:
--   drop function public.presentacion_version(text, bigint); drop function public.presentacion_versiones(text);
--   drop function public.presentacion_guardar(text, jsonb); drop function public.presentacion_leer(text);
--   drop table public.presentacion_historial; drop table public.presentacion_cambios;
