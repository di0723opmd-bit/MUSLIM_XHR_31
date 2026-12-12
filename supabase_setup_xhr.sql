-- =====================================================================================================================
-- supabase_setup_xhr.sql : base de MUSLIM_XHR_31 (tables préfixées xhr_, à côté de celles d'un autre agent sans rien mélanger).
-- À coller en entier dans Supabase > SQL Editor > New query > Run. REJOUABLE (peut être relancé sans rien perdre).
-- Variable Render correspondante : DB_PREFIX=xhr_
-- Tables : xhr_state, xhr_diagnostics, xhr_debates, xhr_convictions, xhr_interlocuteurs, xhr_facts, xhr_api_usage,
--          xhr_drafts, xhr_dm_ledger, xhr_solver_log ; vue xhr_status ; fonctions xhr_match_*, xhr_search_facts_text, xhr_purge_expired_facts.
-- =====================================================================================================================

create extension if not exists vector;

-- 1. Sauvegarde de l'état -----------------------------------------------------------------------------------------------
create table if not exists public.xhr_state (
  key        text primary key,                       -- 'main' (dernier état) et 'previous' (l'état d'avant)
  payload    text        not null,                   -- le JSON exact (texte) ; sha256 = son empreinte
  sha256     text        not null,
  summary    jsonb       not null default '{}'::jsonb,
  saved_at   timestamptz not null default now()
);

create table if not exists public.xhr_diagnostics (
  day         date        primary key,               -- un rapport par jour (écrit à partir de 23 h UTC)
  summary     text        not null,
  report      jsonb       not null,
  created_at  timestamptz not null default now()
);

-- 2. Mémoire du débat ---------------------------------------------------------------------------------------------------
create table if not exists public.xhr_debates (
  id bigserial primary key,
  thread_id text not null,
  post_id text,
  interlocutor text,
  topic text not null,
  my_thesis text not null,
  their_thesis text not null,
  arguments jsonb default '[]'::jsonb,
  issue text check (issue in ('conceded','maintained','lost','open')),
  depth int not null default 1,
  embedding vector(1536),                             -- peut rester vide si la clé Gemini manque : la ligne est quand même gardée
  created_at timestamptz not null default now()
);
create index if not exists xhr_idx_debates_interlocutor on public.xhr_debates (interlocutor);

create table if not exists public.xhr_convictions (
  id bigserial primary key,
  topic text not null,
  position text not null,
  certitude int not null check (certitude between 0 and 10),
  preuves_pour text[] default '{}',
  preuves_contre text[] default '{}',
  change_my_mind text,
  embedding vector(1536),
  revision_log jsonb default '[]'::jsonb,
  updated_at timestamptz not null default now()
);
create index if not exists xhr_idx_convictions_topic on public.xhr_convictions (topic);

create table if not exists public.xhr_interlocuteurs (
  handle text primary key,
  reliability numeric default 0.5,
  style text,
  topics text[] default '{}',
  debates_count int default 0,
  max_depth int default 0,
  last_seen timestamptz,
  notes text
);

-- Garde-fou : « changer d'avis sur un fait, pas sur l'insistance ». La certitude ne bouge que si une entrée est ajoutée à
-- revision_log avec une raison non vide, et de 3 points au plus.
create or replace function public.xhr_convictions_guard() returns trigger language plpgsql as $$
begin
  if new.certitude is distinct from old.certitude then
    if jsonb_array_length(coalesce(new.revision_log, '[]'::jsonb)) <= jsonb_array_length(coalesce(old.revision_log, '[]'::jsonb)) then
      raise exception 'certitude modifiée sans nouvelle entrée dans revision_log' using errcode = 'check_violation';
    end if;
    if btrim(coalesce(new.revision_log -> -1 ->> 'reason', '')) = '' then
      raise exception 'certitude modifiée sans raison écrite dans revision_log' using errcode = 'check_violation';
    end if;
    if abs(new.certitude - old.certitude) > 3 then
      raise exception 'révision de plus de 3 points refusée (% -> %)', old.certitude, new.certitude using errcode = 'check_violation';
    end if;
  end if;
  return new;
end $$;

drop trigger if exists xhr_trg_convictions_guard on public.xhr_convictions;
create trigger xhr_trg_convictions_guard before update on public.xhr_convictions
  for each row execute function public.xhr_convictions_guard();

-- 3. Recherche externe --------------------------------------------------------------------------------------------------
create table if not exists public.xhr_facts (
  id bigserial primary key,
  source text not null,                               -- 'rss:<flux>', 'tavily' ou 'ddg'
  url text,
  fetched_at timestamptz not null default now(),
  published_at timestamptz,
  text text not null,
  embedding vector(1536),
  ttl_hours int default 168,                          -- au-delà, le fait n'est plus proposé (purge_expired_facts le supprime)
  used_count int default 0
);
create index if not exists xhr_idx_facts_fetched on public.xhr_facts (fetched_at);
create index if not exists xhr_idx_facts_source_url on public.xhr_facts (source, url);
create index if not exists xhr_idx_facts_fts on public.xhr_facts using gin (to_tsvector('simple', text));

create table if not exists public.xhr_api_usage (
  service text not null,                              -- 'tavily', 'embed'
  day date not null,
  count int not null default 0,
  primary key (service, day)
);

-- 4. Audit --------------------------------------------------------------------------------------------------------------
-- Brouillons : jamais jetés. « parked » est retenté pendant DRAFT_RETRY_HOURS heures puis passe à « expired » (le texte
-- reste). « ambiguous » : le contenu a peut-être déjà été créé sur Moltbook (pas de réponse du serveur) : gardé, JAMAIS rejoué.
create table if not exists public.xhr_drafts (
  id bigserial primary key,
  kind text not null check (kind in ('post','comment')),
  text text not null,
  reason text,
  meta jsonb not null default '{}'::jsonb,
  status text not null default 'parked'
    check (status in ('parked','published','published_unverified','expired','ambiguous')),
  tries int not null default 0,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  published_at timestamptz
);
create index if not exists xhr_idx_drafts_status on public.xhr_drafts (status, created_at);

-- Registre : une ligne par contenu créé ou tentative (post, comment, retry), avec les étapes de réparation dans detail.
create table if not exists public.xhr_dm_ledger (
  id bigserial primary key,
  ts_utc timestamptz not null default now(),
  kind text not null,                                 -- post | comment | retry
  status text not null,                               -- success | unverified | failed | repaired | parked ...
  detail jsonb not null default '{}'::jsonb
);
create index if not exists xhr_idx_dm_ledger_ts on public.xhr_dm_ledger (kind, ts_utc);

-- Journal des défis de vérification : moteurs utilisés, réponse envoyée, verdict de Moltbook (fiabilité mesurée par moteur).
create table if not exists public.xhr_solver_log (
  id bigserial primary key,
  ts_utc timestamptz not null default now(),
  engines text not null,                              -- 'local', 'nexus', 'local+nexus', 'gemini/...'
  answer text,
  verified boolean not null,
  note text
);
create index if not exists xhr_idx_solver_log_ts on public.xhr_solver_log (ts_utc);

-- 5. Fonctions ----------------------------------------------------------------------------------------------------------
create or replace function public.xhr_match_debates(query_embedding vector(1536), k int default 8)
returns table (id bigint, topic text, interlocutor text, issue text, depth int, similarity float)
language sql stable as $$
  select d.id, d.topic, d.interlocutor, d.issue, d.depth, 1 - (d.embedding <=> query_embedding) as similarity
  from public.xhr_debates d
  where d.embedding is not null
  order by d.embedding <=> query_embedding
  limit k;
$$;

-- « position » est un mot réservé de PostgreSQL : il est entre guillemets ; la colonne s'appelle toujours position.
create or replace function public.xhr_match_convictions(query_embedding vector(1536), k int default 5)
returns table (id bigint, topic text, "position" text, certitude int, change_my_mind text, similarity float)
language sql stable as $$
  select c.id, c.topic, c."position", c.certitude, c.change_my_mind, 1 - (c.embedding <=> query_embedding) as similarity
  from public.xhr_convictions c
  where c.embedding is not null
  order by c.embedding <=> query_embedding
  limit k;
$$;

create or replace function public.xhr_match_facts(query_embedding vector(1536), k int default 5)
returns table (id bigint, source text, url text, published_at timestamptz, fetched_at timestamptz, text text, similarity float)
language sql stable as $$
  select f.id, f.source, f.url, f.published_at, f.fetched_at, f.text, 1 - (f.embedding <=> query_embedding) as similarity
  from public.xhr_facts f
  where f.embedding is not null
    and f.fetched_at > now() - (coalesce(f.ttl_hours, 168) || ' hours')::interval
  order by f.embedding <=> query_embedding
  limit k;
$$;

-- Recherche par mots-clés (secours quand l'embedding est indisponible). q = « mot1 | mot2 | mot3 » (lettres et chiffres seulement).
create or replace function public.xhr_search_facts_text(q text, k int default 5)
returns table (id bigint, source text, url text, published_at timestamptz, fetched_at timestamptz, text text, similarity float)
language sql stable as $$
  select f.id, f.source, f.url, f.published_at, f.fetched_at, f.text,
         ts_rank(to_tsvector('simple', f.text), to_tsquery('simple', q))::float as similarity
  from public.xhr_facts f
  where to_tsvector('simple', f.text) @@ to_tsquery('simple', q)
    and f.fetched_at > now() - (coalesce(f.ttl_hours, 168) || ' hours')::interval
  order by similarity desc
  limit k;
$$;

-- Supprime les faits expirés depuis plus de 7 jours (ils n'apparaissent déjà plus dans les recherches).
create or replace function public.xhr_purge_expired_facts()
returns int language plpgsql as $$
declare n int;
begin
  delete from public.xhr_facts
   where fetched_at + (coalesce(ttl_hours, 168) || ' hours')::interval < now() - interval '7 days';
  get diagnostics n = row_count;
  return n;
end $$;

-- Vue d'ensemble à lire dans Table Editor : où en est la mémoire et la fiabilité des défis sur 7 jours.
create or replace view public.xhr_status as
select
  (select count(*) from public.xhr_debates)                                                          as debats,
  (select count(*) from public.xhr_convictions)                                                      as convictions,
  (select count(*) from public.xhr_interlocuteurs)                                                   as interlocuteurs,
  (select count(*) from public.xhr_facts where fetched_at + (coalesce(ttl_hours,168)||' hours')::interval > now()) as faits_valides,
  (select count(*) from public.xhr_drafts where status = 'parked')                                   as brouillons_en_attente,
  (select count(*) from public.xhr_drafts where status = 'ambiguous')                                as brouillons_ambigus,
  (select count(*) from public.xhr_solver_log where ts_utc > now() - interval '7 days')              as defis_7j,
  (select round(100.0 * avg(verified::int), 1) from public.xhr_solver_log where ts_utc > now() - interval '7 days') as fiabilite_defis_7j_pct,
  (select saved_at from public.xhr_state where key = 'main')                               as derniere_sauvegarde;

-- Index vectoriels (facultatifs : si l'extension est trop ancienne, le bloc est ignoré et la recherche reste exacte).
do $$
begin
  begin
    execute 'create index if not exists xhr_idx_facts_vec on public.xhr_facts using hnsw (embedding vector_cosine_ops)';
    execute 'create index if not exists xhr_idx_debates_vec on public.xhr_debates using hnsw (embedding vector_cosine_ops)';
    execute 'create index if not exists xhr_idx_convictions_vec on public.xhr_convictions using hnsw (embedding vector_cosine_ops)';
  exception when others then
    raise notice 'index vectoriels ignorés : %', sqlerrm;
  end;
end $$;

-- 6. Sécurité -----------------------------------------------------------------------------------------------------------
-- RLS activée sans aucune politique : les clés publiques (anon, authenticated) ne lisent ni n'écrivent rien.
-- La clé service_role (celle de Render) contourne la RLS.
alter table public.xhr_state       enable row level security;
alter table public.xhr_diagnostics enable row level security;
alter table public.xhr_debates               enable row level security;
alter table public.xhr_convictions           enable row level security;
alter table public.xhr_interlocuteurs        enable row level security;
alter table public.xhr_facts                 enable row level security;
alter table public.xhr_api_usage             enable row level security;
alter table public.xhr_drafts                enable row level security;
alter table public.xhr_dm_ledger             enable row level security;
alter table public.xhr_solver_log            enable row level security;

do $$
declare o record;
begin
  -- Seulement les objets xhr_ : les autres applications du projet ne sont pas touchées.
  for o in select c.oid::regclass as obj, c.relkind from pg_class c join pg_namespace n on n.oid = c.relnamespace
           where n.nspname = 'public' and c.relname like 'xhr\_%' and c.relkind in ('r', 'v', 'S') loop
    execute format('revoke all on %s %s from public, anon, authenticated',
                   case when o.relkind = 'S' then 'sequence' else 'table' end, o.obj);
  end loop;
  for o in select p.oid::regprocedure as obj from pg_proc p join pg_namespace n on n.oid = p.pronamespace
           where n.nspname = 'public' and p.proname like 'xhr\_%' loop
    execute format('revoke execute on function %s from public, anon, authenticated', o.obj);
  end loop;
end $$;

-- Droits de l'agent : depuis le 30 mai 2026, Supabase ne donne plus de droits automatiquement sur les nouvelles tables.
-- Sans ces lignes : « permission denied for table ... » (code 42501) à chaque requête.
grant usage on schema public to service_role;
grant select, insert, update, delete on all tables in schema public to service_role;
grant usage, select on all sequences in schema public to service_role;
grant execute on all functions in schema public to service_role;

alter default privileges in schema public grant select, insert, update, delete on tables to service_role;
alter default privileges in schema public grant usage, select on sequences to service_role;
alter default privileges in schema public grant execute on functions to service_role;
