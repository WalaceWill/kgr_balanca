--
-- PostgreSQL database dump
--

-- Dumped from database version 17.5
-- Dumped by pg_dump version 17.5

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Name: tabledefs; Type: TYPE; Schema: public; Owner: postgres
--

CREATE TYPE public.tabledefs AS ENUM (
    'PKEY_INTERNAL',
    'PKEY_EXTERNAL',
    'FKEYS_INTERNAL',
    'FKEYS_EXTERNAL',
    'COMMENTS',
    'FKEYS_NONE',
    'INCLUDE_TRIGGERS',
    'NO_TRIGGERS',
    'SHOWPARTS',
    'ACL_OWNER',
    'ACL_DCL',
    'ACL_POLICIES'
);


ALTER TYPE public.tabledefs OWNER TO postgres;

--
-- Name: pg_get_coldef(text, text, text, boolean); Type: FUNCTION; Schema: public; Owner: postgres
--

CREATE FUNCTION public.pg_get_coldef(in_schema text, in_table text, in_column text, oldway boolean DEFAULT false) RETURNS text
    LANGUAGE plpgsql
    AS $$
DECLARE
v_coldef     text;
v_dt1        text;
v_dt2        text;
v_dt3        text;
v_nullable   boolean;
v_position   int; 
v_identity   text; 
v_hasdflt    boolean; 
v_dfltexpr   text;

BEGIN
  IF oldway THEN 
    SELECT pg_catalog.format_type(a.atttypid, a.atttypmod) INTO v_coldef FROM pg_namespace n, pg_class c, pg_attribute a, pg_type t 
    WHERE n.nspname = in_schema AND n.oid = c.relnamespace AND c.relname = in_table AND a.attname = in_column and a.attnum > 0 AND a.attrelid = c.oid AND a.atttypid = t.oid ORDER BY a.attnum;
    -- RAISE NOTICE 'DEBUG: oldway=%',v_coldef;
  ELSE
    -- a.attrelid::regclass::text, a.attname
    -- Issue#32: bypass the following query which converts to serial and bypasses explicit sequence defs
    -- SELECT CASE WHEN a.atttypid = ANY ('{int,int8,int2}'::regtype[]) AND EXISTS (SELECT FROM pg_attrdef ad WHERE ad.adrelid = a.attrelid AND ad.adnum   = a.attnum AND 
	  -- pg_get_expr(ad.adbin, ad.adrelid) = 'nextval(''' || (pg_get_serial_sequence (a.attrelid::regclass::text, a.attname))::regclass || '''::regclass)') THEN CASE a.atttypid 
	  -- WHEN 'int'::regtype  THEN 'serial' WHEN 'int8'::regtype THEN 'bigserial' WHEN 'int2'::regtype THEN 'smallserial' END ELSE format_type(a.atttypid, a.atttypmod) END AS data_type  
	  -- INTO v_coldef FROM pg_namespace n, pg_class c, pg_attribute a, pg_type t 
	  -- WHERE n.nspname = in_schema AND n.oid = c.relnamespace AND c.relname = in_table AND a.attname = in_column and a.attnum > 0 AND a.attrelid = c.oid AND a.atttypid = t.oid ORDER BY a.attnum;
	  -- RAISE NOTICE 'DEBUG: newway=%',v_coldef;
	  
	  -- WHERE n.nspname = 'sequences' AND n.oid = c.relnamespace AND c.relname = 'atable' AND a.attname = 'key' and a.attnum > 0 AND a.attrelid = c.oid AND a.atttypid = t.oid ORDER BY a.attnum;	  	  
	  --  data_type
		-- -----------
		--  serial

	  -- WHERE n.nspname = 'sequences' AND n.oid = c.relnamespace AND c.relname = 'vectors3' AND a.attname = 'id' and a.attnum > 0 AND a.attrelid = c.oid AND a.atttypid = t.oid ORDER BY a.attnum;	  
    -- data_type
    -- -----------
    -- bigint

    -- Issue#32: show integer types, not serial types as output
    SELECT a.atttypid::regtype AS dt1, format_type(a.atttypid, a.atttypmod) as dt2, t.typname as dt3, CASE WHEN not(a.attnotnull) THEN True ELSE False END AS nullable, 
    -- Issue#36: removed column attgenerated since we do not use it anywhere and not in PGv10
    -- a.attnum, a.attidentity, a.attgenerated, a.atthasdef, pg_get_expr(ad.adbin, ad.adrelid) dfltexpr 
    -- INTO v_dt1, v_dt2, v_dt3, v_nullable, v_position, v_identity, v_generated, v_hasdflt, v_dfltexpr 
    a.attnum, a.attidentity, a.atthasdef, pg_get_expr(ad.adbin, ad.adrelid) dfltexpr 
    INTO v_dt1, v_dt2, v_dt3, v_nullable, v_position, v_identity, v_hasdflt, v_dfltexpr 
    FROM pg_attribute a JOIN pg_class c ON (a.attrelid = c.oid) JOIN pg_type t ON (a.atttypid = t.oid) LEFT JOIN pg_attrdef ad ON (a.attrelid = ad.adrelid AND a.attnum = ad.adnum) 
    -- WHERE c.relkind in ('r','p') AND a.attnum > 0 AND NOT a.attisdropped AND c.relnamespace::regnamespace::text = in_schema AND c.relname = in_table AND a.attname = in_column;
    WHERE c.relkind in ('r','p') AND a.attnum > 0 AND NOT a.attisdropped AND c.relnamespace::regnamespace::text = quote_ident(in_schema) AND c.relname = in_table AND a.attname = in_column;
	  -- RAISE NOTICE 'schema=%  table=%  column=%  dt1=%  dt2=%  dt3=%  nullable=%  pos=%  identity=%   HasDefault=%  DeftExpr=%', in_schema, in_table, in_column, v_dt1,v_dt2,v_dt3,v_nullable,v_position,v_identity,v_hasdflt,v_dfltexpr;

	  --   WHERE c.relkind in ('r','p') AND a.attnum > 0 AND NOT a.attisdropped AND c.relnamespace::regnamespace::text = 'sequences' AND c.relname = 'atable' AND a.attname = 'key';
		--    dt1   |   dt2   | dt3  | nullable | attnum | attidentity | attgenerated | atthasdef |                      dfltexpr
		-- ---------+---------+------+----------+--------+-------------+--------------+-----------+-----------------------------------------------------
		--  integer | integer | int4 | f        |      1 |             |              | t         | nextval('sequences.explicitsequence_key'::regclass)
		
		--     WHERE c.relkind in ('r','p') AND a.attnum > 0 AND NOT a.attisdropped AND c.relnamespace::regnamespace::text = 'sequences' AND c.relname = 'vectors3' AND a.attname = 'id';
		--   dt1   |  dt2   | dt3  | nullable | attnum | attidentity | attgenerated | atthasdef | dfltexpr
		-- --------+--------+------+----------+--------+-------------+--------------+-----------+----------
		--  bigint | bigint | int8 | f        |      1 | d           |              | f         |

    -- Issue#32 handled in calling routine, not here
 	  -- CREATE TABLE atable (key integer NOT NULL default nextval('explicitsequence_key'), avalue text);
	  -- IF v_dfltexpr IS NULL OR v_dfltexpr = '' THEN
    -- v_coldef = v_dt1;
    v_coldef = v_dt2;
	  
  END IF;
  RETURN v_coldef;
END;
$$;


ALTER FUNCTION public.pg_get_coldef(in_schema text, in_table text, in_column text, oldway boolean) OWNER TO postgres;

--
-- Name: pg_get_tabledef(character varying, character varying, boolean, public.tabledefs[]); Type: FUNCTION; Schema: public; Owner: postgres
--

CREATE FUNCTION public.pg_get_tabledef(in_schema character varying, in_table character varying, _verbose boolean, VARIADIC arr public.tabledefs[] DEFAULT '{}'::public.tabledefs[]) RETURNS text
    LANGUAGE plpgsql
    AS $_$
  DECLARE
    v_version        text := '2.3 December 26, 2024  GNU General Public License 3.0';
    v_schema    text := '';
    v_coldef    text := '';
    v_qualified text := '';
    v_table_ddl text;
    v_table_oid int;
    v_colrec record;
    v_constraintrec record;
    v_trigrec       record;
    v_indexrec record;
    v_rec           record;
    v_constraint_name text;
    v_constraint_def  text;
    v_pkey_def        text := '';
    v_fkey_def        text := '';
    v_fkey_defs       text := '';
    v_trigger text := '';
    v_partition_key text := '';
    v_partbound text;
    v_parent text;
    v_parent_schema text;
    v_persist text;
    v_seqname text := '';
    v_temp  text := ''; 
    v_temp2 text;
    v_relopts text;
    v_tablespace text;
    v_pgversion int;
    v_context text := '';
    bSerial boolean;
    bPartition boolean;
    bInheritance boolean;
    bRelispartition boolean;
    constraintarr text[] := '{}';
    constraintelement text;
    bSkip boolean;
	  bVerbose boolean := False;
	  v_cnt1   integer;
	  v_cnt2   integer;
	  search_path_old text := '';
	  search_path_new text := '';
	  v_partial    boolean;
	  v_pos        integer;
	  v_partinfo   text := '';
	  v_oid        oid;
	  v_partkeydef text := '';
	  v_owner      text := '';
	  v_acl        text := '';

    -- assume defaults for ENUMs at the getgo	
  	pkcnt            int := 0;
  	fkcnt            int := 0;
	  trigcnt          int := 0;
	  cmtcnt           int := 0;
	  showpartscnt     int := 0;
	  aclownercnt      int := 0;
	  acldclcnt        int := 0;
	  aclpolicycnt     int := 0;
    pktype           public.tabledefs := 'PKEY_INTERNAL';
    fktype           public.tabledefs := 'FKEYS_INTERNAL';
    trigtype         public.tabledefs := 'NO_TRIGGERS';
    arglen           integer;
  	vargs            text;
	  avarg            public.tabledefs;

    -- exception variables
    v_ret            text;
    v_diag1          text;
    v_diag2          text;
    v_diag3          text;
    v_diag4          text;
    v_diag5          text;
    v_diag6          text;
	
  BEGIN
    SET client_min_messages = 'notice';
    IF _verbose THEN bVerbose = True; END IF;
    
    SELECT setting from pg_settings where name = 'server_version_num' INTO v_pgversion;
    IF bVerbose THEN RAISE NOTICE 'pg_get_tabledef() version=%    PG version=%', v_version, v_pgversion; END IF;
    
    -- v17 fix: handle case-sensitive  
    -- v_qualified = in_schema || '.' || in_table;
	
    arglen := array_length($4, 1);
    IF arglen IS NULL THEN
        -- nothing to do, so assume defaults
        NULL;
    ELSE
        -- loop thru args
        -- IF 'NO_TRIGGERS' = ANY ($4)
        -- select array_to_string($4, ',', '***') INTO vargs;
        IF bVerbose THEN RAISE NOTICE 'arguments=%', $4; END IF;
        FOREACH avarg IN ARRAY $4 LOOP
            IF bVerbose THEN RAISE NOTICE 'arg=%', avarg; END IF;
            IF avarg = 'FKEYS_INTERNAL' OR avarg = 'FKEYS_EXTERNAL' OR avarg = 'FKEYS_NONE' THEN
                fkcnt = fkcnt + 1;
                fktype = avarg;
            ELSEIF avarg = 'INCLUDE_TRIGGERS' OR avarg = 'NO_TRIGGERS' THEN
                trigcnt = trigcnt + 1;
                trigtype = avarg;
            ELSEIF avarg = 'PKEY_EXTERNAL' THEN
                pkcnt = pkcnt + 1;
                pktype = avarg;				                
            ELSEIF avarg = 'COMMENTS' THEN
                cmtcnt = cmtcnt + 1;
            -- Issue#33 check for dups
            ELSEIF avarg = 'SHOWPARTS' THEN
                showpartscnt = showpartscnt + 1;                
            -- Issue#27
            ELSEIF avarg = 'ACL_OWNER' THEN
                aclownercnt = aclownercnt + 1;                                
            -- Issue#35
            ELSEIF avarg = 'ACL_DCL' THEN
                acldclcnt = acldclcnt + 1;                                                
            ELSEIF avarg = 'ACL_POLICIES' THEN
                aclpolicycnt = aclpolicycnt + 1;                     
                
            END IF;
        END LOOP;
        IF fkcnt > 1 THEN 
  	        RAISE WARNING 'Only one foreign key option can be provided. You provided %', fkcnt;
	          RETURN '';
        ELSEIF trigcnt > 1 THEN 
            RAISE WARNING 'Only one trigger option can be provided. You provided %', trigcnt;
            RETURN '';
        ELSEIF pkcnt > 1 THEN 
            RAISE WARNING 'Only one pkey option can be provided. You provided %', pkcnt;
            RETURN '';			
        ELSEIF cmtcnt > 1 THEN 
            RAISE WARNING 'Only one comments option can be provided. You provided %', cmtcnt;
            RETURN '';			
        ELSEIF showpartscnt > 1 THEN 
            RAISE WARNING 'Only one SHOWPARTS option can be provided. You provided %', showpartscnt;
            RETURN '';			
        -- Issue#27
        ELSEIF aclownercnt > 1 THEN 
            RAISE WARNING 'Only one ACL_OWNER option can be provided. You provided %', aclownercnt;
            RETURN '';			
        -- Issue#35            
        ELSEIF acldclcnt > 1 THEN 
            RAISE WARNING 'Only one ACL_DCL option can be provided. You provided %', acldclcnt;
            RETURN '';			
        ELSEIF aclpolicycnt > 1 THEN 
            RAISE WARNING 'Only one ACL_POLICIES option can be provided. You provided %', aclpolicycnt;
            RETURN '';			
            
        END IF;		   		   
    END IF;

    -- Issue#31 - always handle case-sensitive schemas
    v_schema = quote_ident(in_schema);
    -- RAISE NOTICE 'DEBUG: schema qualified:%  before:%', v_schema, in_schema;

    -- Issue#27 get owner info too
    SELECT c.oid, pg_catalog.pg_get_userbyid(c.relowner) INTO v_table_oid, v_owner FROM pg_catalog.pg_class c LEFT JOIN pg_catalog.pg_namespace n ON n.oid = c.relnamespace
    WHERE c.relkind in ('r','p') AND c.relname = in_table AND n.nspname = in_schema;

   -- set search_path = public before we do anything to force explicit schema qualification but dont forget to set it back before exiting...
    SELECT setting INTO search_path_old FROM pg_settings WHERE name = 'search_path';

    SELECT REPLACE(REPLACE(setting, '"$user"', '$user'), '$user', '"$user"') INTO search_path_old
    FROM pg_settings
    WHERE name = 'search_path';
    -- RAISE NOTICE 'DEBUG tableddl: saving old search_path: ***%***', search_path_old;
    EXECUTE 'SET search_path = "public"';
    SELECT setting INTO search_path_new FROM pg_settings WHERE name = 'search_path';
    -- RAISE NOTICE 'DEBUG tableddl: using new search path=***%***', search_path_new;
    
    -- throw an error if table was not found
    IF (v_table_oid IS NULL) THEN
      RAISE EXCEPTION 'schema(%) table(%) does not exist %', v_schema, in_table, v_schema || '.' || in_table;
    END IF;    

    -- get user-defined tablespaces if applicable
    SELECT tablespace INTO v_temp FROM pg_tables WHERE schemaname = in_schema and tablename = in_table and tablespace IS NOT NULL;
    IF v_temp IS NULL THEN
      v_tablespace := 'TABLESPACE pg_default';
    ELSE
      v_tablespace := 'TABLESPACE ' || v_temp;
    END IF;
    
    -- also see if there are any SET commands for this table, ie, autovacuum_enabled=off, fillfactor=70
    WITH relopts AS (SELECT unnest(c.reloptions) relopts FROM pg_class c, pg_namespace n WHERE n.nspname = in_schema and n.oid = c.relnamespace and c.relname = in_table) 
    SELECT string_agg(r.relopts, ', ') as relopts INTO v_temp from relopts r;
    IF v_temp IS NULL THEN
      v_relopts := '';
    ELSE
      v_relopts := ' WITH (' || v_temp || ')';
    END IF;
    
    -- Issue#27: set owner ACL info
    IF aclownercnt = 1 OR acldclcnt = 1 THEN
        v_acl = 'ALTER TABLE IF EXISTS ' || quote_ident(in_schema) || '.' || quote_ident(in_table) || ' OWNER TO ' || v_owner || ';' || E'\n' || E'\n';
    END IF;
    
    -- Issue#35: add all other ACL info if directed
    -- only valid in PG 13 and above
    IF acldclcnt = 1 THEN
        -- do the revokes first
        Select 'REVOKE ALL ON TABLE ' || rtg.table_schema || '.' || rtg.table_name || ' FROM ' ||  string_agg(distinct rtg.grantee, ',' ORDER BY rtg.grantee) || ';' INTO v_temp 
		    FROM information_schema.role_table_grants rtg, pg_class c, pg_namespace n  WHERE n.nspname = quote_ident(in_schema) AND n.oid = c.relnamespace AND c.relkind in ('r','p') AND quote_ident(c.relname) = quote_ident(in_table)
        AND n.nspname = rtg.table_schema AND c.relname = rtg.table_name AND pg_catalog.pg_get_userbyid(c.relowner) <> rtg.grantee GROUP BY rtg.table_schema, rtg.table_name ORDER BY 1;
        IF v_temp <> '' THEN
            v_acl = v_acl || v_temp || E'\n' || E'\n';
        END IF;
        
        -- do the grants
        FOR v_rec IN
        WITH ACLs AS (SELECT rtg.grantee as arole,  
				CASE WHEN string_agg(rtg.privilege_type, ',' ORDER BY rtg.privilege_type) = 'DELETE,INSERT,REFERENCES,SELECT,TRIGGER,TRUNCATE,UPDATE' THEN 'ALL' ELSE string_agg(rtg.privilege_type, ',' ORDER BY rtg.privilege_type) END as privs 
				FROM information_schema.role_table_grants rtg, pg_class c, pg_namespace n  WHERE n.nspname = quote_ident(in_schema) AND n.oid = c.relnamespace AND c.relkind in ('r','p') AND c.relname = quote_ident(in_table)
				AND n.nspname = rtg.table_schema AND c.relname = rtg.table_name AND pg_catalog.pg_get_userbyid(c.relowner) <> rtg.grantee AND rtg.grantor <> rtg.grantee GROUP BY 1 ORDER BY 1)
        SELECT 'GRANT ' || acls.privs || ' ON TABLE ' || quote_ident(in_schema) || '.' || quote_ident(in_table) || ' TO ' || acls.arole || ';' as grants FROM ACLs
        LOOP
            v_acl = v_acl || v_rec.grants || E'\n';
        END LOOP;
    END IF;
    
    -- Issue#35: RLS/policies only started in PG version 13
    IF aclpolicycnt = 1 AND v_pgversion > 130000 THEN     
        v_acl = v_acl || E'\n';
        
        -- Enable row security if called for
        SELECT CASE WHEN p.polpermissive IS TRUE THEN 'true' ELSE 'false' END INTO v_temp 
        FROM pg_class c, pg_namespace n, pg_policy p WHERE n.nspname = quote_ident(in_schema) AND c.relkind in ('p','r') AND c.relname = quote_ident(in_table) AND c.oid = p.polrelid limit 1;
        IF v_temp = 'true' THEN
            v_acl =  v_acl || 'ALTER TABLE ' || quote_ident(in_schema) || '.' || quote_ident(in_table) || ' ENABLE ROW LEVEL SECURITY;' || E'\n';
        END IF;
        
        -- get policies if found
        -- For other cases to handle see examples in: https://www.postgresql.org/docs/current/ddl-rowsecurity.html
        FOR v_rec IN
        SELECT c.oid, n.nspname, c.relname, c.relrowsecurity, p.polname, p.polpermissive, pg_get_expr(p.polqual, p.polrelid) _using, pg_get_expr(p.polwithcheck, p.polrelid) acheck, 
        CASE WHEN p.polroles = '{0}' THEN '' ELSE pg_catalog.array_to_string(array(select rolname from pg_catalog.pg_roles where oid = any (p.polroles) order by 1),',') END polroles, p.polcmd, 
        'CREATE POLICY ' ||  p.polname || ' ON ' || n.nspname || '.' || c.relname || CASE WHEN p.polpermissive THEN ' AS PERMISSIVE ' ELSE ' ' END  || 
        CASE p.polcmd WHEN 'r' THEN 'FOR SELECT' WHEN 'a' THEN 'FOR SELECT' WHEN 'w' THEN 'FOR UPDATE' WHEN 'd' THEN 'FOR DELETE' ELSE 'FOR ALL'    END || ' TO ' || 
        CASE WHEN p.polroles = '{0}' THEN 'public' ELSE pg_catalog.array_to_string(array(select rolname from pg_catalog.pg_roles where oid = any (p.polroles) order by 1),',') END || 
        CASE WHEN pg_get_expr(p.polqual, p.polrelid) IS NOT NULL THEN ' USING (' || pg_get_expr(p.polqual, p.polrelid) || ')' ELSE '' END ||
        CASE WHEN pg_get_expr(p.polwithcheck, p.polrelid) IS NOT NULL THEN ' WITH CHECK (' || pg_get_expr(p.polwithcheck, p.polrelid) || ')' ELSE '' END || ';' as apolicy
        FROM pg_class c, pg_namespace n, pg_policy p WHERE n.nspname = quote_ident(in_schema) AND c.relkind in ('p','r') AND c.relname = quote_ident(in_table) AND c.oid = p.polrelid ORDER BY apolicy
        LOOP
           v_acl  = v_acl || v_rec.apolicy || E'\n'; 
        END LOOP;
    END IF;
    
    -- -----------------------------------------------------------------------------------
    -- Create table defs for partitions/children using inheritance or declarative methods.
    -- inheritance: pg_class.relkind = 'r'   pg_class.relispartition=false   pg_class.relpartbound is NULL
    -- declarative: pg_class.relkind = 'r'   pg_class.relispartition=true    pg_class.relpartbound is NOT NULL
    -- -----------------------------------------------------------------------------------
    v_partbound := '';
    bPartition := False;
    bInheritance := False;
    IF v_pgversion < 100000 THEN
      -- Issue#11: handle parent schema
      SELECT c2.relname parent, c2.relnamespace::regnamespace INTO v_parent, v_parent_schema from pg_class c1, pg_namespace n, pg_inherits i, pg_class c2
      WHERE n.nspname = in_schema and n.oid = c1.relnamespace and c1.relname = in_table and c1.oid = i.inhrelid and i.inhparent = c2.oid and c1.relkind = 'r';      
      IF (v_parent IS NOT NULL) THEN
        bPartition   := True;
        bInheritance := True;
      END IF;
    ELSE
      -- Issue#11: handle parent schema
      SELECT c2.relname parent, c1.relispartition, pg_get_expr(c1.relpartbound, c1.oid, true), c2.relnamespace::regnamespace INTO v_parent, bRelispartition, v_partbound, v_parent_schema from pg_class c1, pg_namespace n, pg_inherits i, pg_class c2
      WHERE n.nspname = in_schema and n.oid = c1.relnamespace and c1.relname = in_table and c1.oid = i.inhrelid and i.inhparent = c2.oid and c1.relkind = 'r';
      IF (v_parent IS NOT NULL) THEN
        bPartition   := True;
        IF bRelispartition THEN
          bInheritance := False;
        ELSE
          bInheritance := True;
        END IF;
      END IF;
    END IF;
    IF bPartition THEN
      --Issue#17 fix for case-sensitive tables
		  -- SELECT count(*) INTO v_cnt1 FROM information_schema.tables t WHERE EXISTS (SELECT REGEXP_MATCHES(s.table_name, '([A-Z]+)','g') FROM information_schema.tables s 
		  -- WHERE t.table_schema=s.table_schema AND t.table_name=s.table_name AND t.table_schema = quote_ident(in_schema) AND t.table_name = quote_ident(in_table) AND t.table_type = 'BASE TABLE');      
		  SELECT count(*) INTO v_cnt1 FROM information_schema.tables t WHERE EXISTS (SELECT REGEXP_MATCHES(s.table_name, '([A-Z]+)','g') FROM information_schema.tables s 
		  WHERE t.table_schema=s.table_schema AND t.table_name=s.table_name AND t.table_schema = in_schema AND t.table_name = in_table AND t.table_type = 'BASE TABLE');      		  
		  
      --Issue#19 put double-quotes around SQL keyword column names
      -- Issue#121: fix keyword lookup for table name not column name that does not apply here
      -- SELECT COUNT(*) INTO v_cnt2 FROM pg_get_keywords() WHERE word = v_colrec.column_name AND catcode = 'R';
      SELECT COUNT(*) INTO v_cnt2 FROM pg_get_keywords() WHERE word = in_table AND catcode = 'R';
		  
      IF bInheritance THEN
        -- inheritance-based
        IF v_cnt1 > 0 OR v_cnt2 > 0 THEN
          -- Issue#31 fix
          -- v_table_ddl := 'CREATE TABLE ' || in_schema || '."' || in_table || '"( '|| E'\n';        
          v_table_ddl := 'CREATE TABLE ' || v_schema || '."' || in_table || '"( '|| E'\n';        
        ELSE
          -- Issue#31 fix
          -- v_table_ddl := 'CREATE TABLE ' || in_schema || '.' || in_table || '( '|| E'\n';                
          v_table_ddl := 'CREATE TABLE ' || v_schema || '.' || in_table || '( '|| E'\n';                
        END IF;

        -- Jump to constraints section to add the check constraints
      ELSE
        -- declarative-based
        IF v_relopts <> '' THEN
          IF v_cnt1 > 0 OR v_cnt2 > 0 THEN
            -- Issue#31 fix
            -- v_table_ddl := 'CREATE TABLE ' || in_schema || '."' || in_table || '" PARTITION OF ' || in_schema || '.' || v_parent || ' ' || v_partbound || v_relopts || ' ' || v_tablespace || '; ' || E'\n';
            v_table_ddl := 'CREATE TABLE ' || v_schema || '."' || in_table || '" PARTITION OF ' || v_schema || '.' || v_parent || ' ' || v_partbound || v_relopts || ' ' || v_tablespace || '; ' || E'\n';
				  ELSE
				    -- Issue#31 fix
				    -- v_table_ddl := 'CREATE TABLE ' || in_schema || '.' || in_table || ' PARTITION OF ' || in_schema || '.' || v_parent || ' ' || v_partbound || v_relopts || ' ' || v_tablespace || '; ' || E'\n';
				    v_table_ddl := 'CREATE TABLE ' || v_schema || '.' || in_table || ' PARTITION OF ' || v_schema || '.' || v_parent || ' ' || v_partbound || v_relopts || ' ' || v_tablespace || '; ' || E'\n';
				  END IF;
        ELSE
          IF v_cnt1 > 0 OR v_cnt2 > 0 THEN
            -- Issue#31 fix
            -- v_table_ddl := 'CREATE TABLE ' || in_schema || '."' || in_table || '" PARTITION OF ' || in_schema || '.' || v_parent || ' ' || v_partbound || ' ' || v_tablespace || '; ' || E'\n';
            v_table_ddl := 'CREATE TABLE ' || v_schema || '."' || in_table || '" PARTITION OF ' || v_schema || '.' || v_parent || ' ' || v_partbound || ' ' || v_tablespace || '; ' || E'\n';
				  ELSE
				    -- Issue#31 fix
				    -- v_table_ddl := 'CREATE TABLE ' || in_schema || '.' || in_table || ' PARTITION OF ' || in_schema || '.' || v_parent || ' ' || v_partbound || ' ' || v_tablespace || '; ' || E'\n';
				    v_table_ddl := 'CREATE TABLE ' || v_schema || '.' || in_table || ' PARTITION OF ' || v_schema || '.' || v_parent || ' ' || v_partbound || ' ' || v_tablespace || '; ' || E'\n';
				  END IF;
        END IF;
        -- Jump to constraints and index section to add the check constraints and indexes and perhaps FKeys
      END IF;
    END IF;
	  IF bVerbose THEN RAISE NOTICE '(1)tabledef so far: %', v_table_ddl; END IF;

    IF NOT bPartition THEN
      -- see if this is unlogged or temporary table
      select c.relpersistence into v_persist from pg_class c, pg_namespace n where n.nspname = in_schema and n.oid = c.relnamespace and c.relname = in_table and c.relkind = 'r';
      IF v_persist = 'u' THEN
        v_temp := 'UNLOGGED';
      ELSIF v_persist = 't' THEN
        v_temp := 'TEMPORARY';
      ELSE
        v_temp := '';
      END IF;
    END IF;
    
    -- start the create definition for regular tables unless we are in progress creating an inheritance-based child table
    IF NOT bPartition THEN
      --Issue#17 fix for case-sensitive tables
      -- SELECT count(*) INTO v_cnt1 FROM information_schema.tables t WHERE EXISTS (SELECT REGEXP_MATCHES(s.table_name, '([A-Z]+)','g') FROM information_schema.tables s 
      -- WHERE t.table_schema=s.table_schema AND t.table_name=s.table_name AND t.table_schema = quote_ident(in_schema) AND t.table_name = quote_ident(in_table) AND t.table_type = 'BASE TABLE');   
      SELECT count(*) INTO v_cnt1 FROM information_schema.tables t WHERE EXISTS (SELECT REGEXP_MATCHES(s.table_name, '([A-Z]+)','g') FROM information_schema.tables s 
      WHERE t.table_schema=s.table_schema AND t.table_name=s.table_name AND t.table_schema = in_schema AND t.table_name = in_table AND t.table_type = 'BASE TABLE');         
      IF v_cnt1 > 0 THEN
        -- Issue#31 fix
        -- v_table_ddl := 'CREATE ' || v_temp || ' TABLE ' || in_schema || '."' || in_table || '" (' || E'\n';
        v_table_ddl := 'CREATE ' || v_temp || ' TABLE ' || v_schema || '."' || in_table || '" (' || E'\n';
      ELSE
        -- Issue#31 fix
        -- v_table_ddl := 'CREATE ' || v_temp || ' TABLE ' || in_schema || '.' || in_table || ' (' || E'\n';
        v_table_ddl := 'CREATE ' || v_temp || ' TABLE ' || v_schema || '.' || in_table || ' (' || E'\n';
      END IF;
    END IF;
    -- RAISE NOTICE 'DEBUG2: tabledef so far: %', v_table_ddl;    
    -- define all of the columns in the table unless we are in progress creating an inheritance-based child table
    IF NOT bPartition THEN
      FOR v_colrec IN
        SELECT c.column_name, c.data_type, c.udt_name, c.udt_schema, c.character_maximum_length, c.is_nullable, c.column_default, c.numeric_precision, c.numeric_scale, c.is_identity, c.identity_generation, c.is_generated, c.generation_expression        
        FROM information_schema.columns c WHERE (table_schema, table_name) = (in_schema, in_table) ORDER BY ordinal_position
      LOOP
         -- v17 fix: handle case-sensitive for pg_get_serial_sequence that requires SQL Identifier handling
         -- SELECT pg_get_serial_sequence(v_qualified, v_colrec.column_name) into v_temp;
         -- v17 fix: handle case-sensitive for pg_get_serial_sequence that requires SQL Identifier handling
         -- SELECT CASE WHEN pg_get_serial_sequence(v_qualified, v_colrec.column_name) IS NOT NULL THEN True ELSE False END into bSerial;
         SELECT pg_get_serial_sequence(quote_ident(in_schema) || '.' || quote_ident(in_table), v_colrec.column_name) into v_seqname;         
         IF v_seqname IS NULL THEN v_seqname = ''; END IF;
         SELECT CASE WHEN pg_get_serial_sequence(quote_ident(in_schema) || '.' || quote_ident(in_table), v_colrec.column_name) IS NOT NULL THEN True ELSE False END into bSerial;          
         
         -- Issue#36: call pg_get_coldef() differently
         IF v_pgversion < 100000 THEN
             SELECT public.pg_get_coldef(in_schema, in_table,v_colrec.column_name,true) INTO v_coldef;                  
         ELSE
             SELECT public.pg_get_coldef(in_schema, in_table,v_colrec.column_name) INTO v_coldef;         
         END IF;

         IF bVerbose THEN 
             -- RAISE NOTICE '(col loop) coldef=%  name=%  type=%  udt_name=%  default=%  is_generated=%  gen_expr=%  Serial=%  SeqName=%', 
             --                       v_coldef, v_colrec.column_name, v_colrec.data_type, v_colrec.udt_name, v_colrec.column_default, v_colrec.is_generated, v_colrec.generation_expression, bSerial, v_seqname;
             RAISE NOTICE '(col loop) coldef=%  name=%  type=%  udt_name=%  default=%  is_generated=%  gen_expr=%  Serial=%  SeqName=%', 
                                      v_coldef, v_colrec.column_name, v_colrec.data_type, quote_ident(v_colrec.udt_name), v_colrec.column_default, v_colrec.is_generated, v_colrec.generation_expression, bSerial, v_seqname;                                      
         END IF;
         
         --Issue#17 put double-quotes around case-sensitive column names
         SELECT COUNT(*) INTO v_cnt1 FROM information_schema.columns t WHERE EXISTS (SELECT REGEXP_MATCHES(s.column_name, '([A-Z]+)','g') FROM information_schema.columns s 
         WHERE t.table_schema=s.table_schema and t.table_name=s.table_name and t.column_name=s.column_name AND t.table_schema = quote_ident(in_schema) AND column_name = v_colrec.column_name);         

         --Issue#19 put double-quotes around SQL keyword column names         
         SELECT COUNT(*) INTO v_cnt2 FROM pg_get_keywords() WHERE word = v_colrec.column_name AND catcode = 'R';
         
         IF v_cnt1 > 0 OR v_cnt2 > 0 THEN
           v_table_ddl := v_table_ddl || '  "' || v_colrec.column_name || '" ';
         ELSE
           v_table_ddl := v_table_ddl || '  ' || v_colrec.column_name || ' ';
         END IF;
         
         IF v_colrec.column_default ILIKE 'nextval%' THEN
             -- Issue#32: handle explicit sequences for serial types as well simulating pg_dump manner.
             v_temp = v_colrec.data_type || ' NOT NULL DEFAULT ' || v_colrec.column_default;
         
         ELSEIF v_colrec.is_generated = 'ALWAYS' and v_colrec.generation_expression IS NOT NULL THEN
             -- Issue#23: Handle autogenerated columns and rewrite as a simpler IF THEN ELSE branch instead of a much more complex embedded CASE STATEMENT
             -- searchable tsvector GENERATED ALWAYS AS (to_tsvector('simple'::regconfig, COALESCE(translate(email, '@.-'::citext, ' '::text), ''::text)) ) STORED
             v_temp = v_colrec.data_type || ' GENERATED ALWAYS AS (' || v_colrec.generation_expression || ') STORED ';
             
         ELSEIF v_colrec.udt_name in ('geometry') THEN
             --Issue#30 fix handle geometries separately and use coldef func on it
             -- Issue#36: call pg_get_coldef() differently
						 IF v_pgversion < 100000 THEN
						     v_temp = public.pg_get_coldef(in_schema, in_table,v_colrec.column_name, true);
						 ELSE
						     v_temp = public.pg_get_coldef(in_schema, in_table,v_colrec.column_name);
						 END IF;

         ELSEIF v_colrec.udt_name in ('box2d', 'box2df', 'box3d', 'geography', 'geometry_dump', 'gidx', 'spheroid', 'valid_detail') THEN         
		         v_temp = v_colrec.udt_name;

		     ELSEIF v_colrec.data_type = 'USER-DEFINED' THEN
		         -- Issue#31 fix
		         -- v_temp = v_colrec.udt_schema || '.' || v_colrec.udt_name;
		         -- Issue#37 handle case-sensitive user-defined types
		         -- v_temp = quote_ident(v_colrec.udt_schema) || '.' || v_colrec.udt_name;
		         v_temp = quote_ident(v_colrec.udt_schema) || '.' || quote_ident(v_colrec.udt_name);

		     ELSEIF v_colrec.data_type = 'ARRAY' THEN
   		       -- Issue#6 fix: handle arrays
             
             -- Issue#36: call pg_get_coldef() differently
						 IF v_pgversion < 100000 THEN
						     v_temp = public.pg_get_coldef(in_schema, in_table,v_colrec.column_name, true);
						 ELSE
						     v_temp = public.pg_get_coldef(in_schema, in_table,v_colrec.column_name);
						 END IF;
   		       
             -- v17 fix: handle case-sensitive for pg_get_serial_sequence that requires SQL Identifier handling
  		       -- WHEN pg_get_serial_sequence(v_qualified, v_colrec.column_name) IS NOT NULL 

		     ELSEIF pg_get_serial_sequence(quote_ident(in_schema) || '.' || quote_ident(in_table), v_colrec.column_name) IS NOT NULL THEN
		         -- Issue#8 fix: handle serial. Note: NOT NULL is implied so no need to declare it explicitly

             -- Issue#36: call pg_get_coldef() differently
						 IF v_pgversion < 100000 THEN
						     v_temp = public.pg_get_coldef(in_schema, in_table,v_colrec.column_name, true);
						 ELSE
						     v_temp = public.pg_get_coldef(in_schema, in_table,v_colrec.column_name);
						 END IF;
		         
         --ELSEIF (v_colrec.data_type = 'character varying' or v_colrec.udt_name = 'varchar') AND v_colrec.character_maximum_length IS NOT NULL THEN
		     ELSE
		         -- Issue#31 fix
		         -- v_temp = v_colrec.data_type;
		         v_temp = v_coldef;
         END IF;

         -- handle IDENTITY columns
		     IF v_colrec.is_identity = 'YES' THEN
		         IF v_colrec.identity_generation = 'ALWAYS' THEN 
		             v_temp = v_temp || ' GENERATED ALWAYS AS IDENTITY NOT NULL';
		         ELSE
		             v_temp = v_temp || ' GENERATED BY DEFAULT AS IDENTITY NOT NULL';
		         END IF;
         -- Issue#31: no need to add stuff since we get the coldef definition now above		         
         -- ELSEIF v_colrec.character_maximum_length IS NOT NULL THEN 
         --     v_temp = v_temp || ('(' || v_colrec.character_maximum_length || ')');
         -- ELSEIF v_colrec.numeric_precision > 0 AND v_colrec.numeric_scale > 0 THEN 
         --     v_temp = v_temp || '(' || v_colrec.numeric_precision || ',' || v_colrec.numeric_scale || ')';
         END IF;
         
         -- Handle NULL/NOT NULL
         IF POSITION('NOT NULL ' IN v_temp) > 0 THEN
             -- Issue#32: for explicit sequences with nextval, we already handled NOT NULL, so ignore    
             NULL;
         
         ELSEIF bSerial AND v_colrec.is_identity = 'NO' THEN 
             -- Issue#28 - added identity check 
             v_temp = v_temp || ' NOT NULL';
         
         ELSEIF v_colrec.is_nullable = 'NO' AND v_colrec.is_identity = 'NO' THEN 
             -- Issue#28 - added identity check              
             v_temp = v_temp || ' NOT NULL';

         ELSEIF v_colrec.is_nullable = 'YES' THEN
             v_temp = v_temp || ' NULL';
         END IF;

         -- Handle defaults
         -- Issue#32 fix
          -- IF v_colrec.column_default IS NOT null AND NOT bSerial THEN 
         IF v_colrec.column_default IS NOT null AND NOT bSerial AND v_colrec.column_default NOT ILIKE 'nextval%' THEN          
             -- RAISE NOTICE 'Setting default for column, %', v_colrec.column_name;
             v_temp = v_temp || (' DEFAULT ' || v_colrec.column_default);
         END IF;
         
         v_temp = v_temp || ',' || E'\n';
         -- RAISE NOTICE 'column def2=%', v_temp;
         v_table_ddl := v_table_ddl || v_temp;
         -- RAISE NOTICE 'tabledef=%', v_table_ddl;
         
         IF bVerbose THEN RAISE NOTICE 'tabledef: %', v_table_ddl; END IF;
      END LOOP;
    END IF;
    IF bVerbose THEN RAISE NOTICE '(2)tabledef so far: %', v_table_ddl; END IF;
        
    -- define all the constraints: conparentid does not exist pre PGv11
    IF v_pgversion < 110000 THEN
      FOR v_constraintrec IN
        SELECT con.conname as constraint_name, con.contype as constraint_type,
          CASE
            WHEN con.contype = 'p' THEN 1 -- primary key constraint
            WHEN con.contype = 'u' THEN 2 -- unique constraint
            WHEN con.contype = 'f' THEN 3 -- foreign key constraint
            WHEN con.contype = 'c' THEN 4
            ELSE 5
          END as type_rank,
          pg_get_constraintdef(con.oid) as constraint_definition
        FROM pg_catalog.pg_constraint con JOIN pg_catalog.pg_class rel ON rel.oid = con.conrelid JOIN pg_catalog.pg_namespace nsp ON nsp.oid = connamespace
        WHERE nsp.nspname = in_schema AND rel.relname = in_table ORDER BY type_rank
      LOOP
        v_constraint_name := v_constraintrec.constraint_name;
        v_constraint_def  := v_constraintrec.constraint_definition;
        IF v_constraintrec.type_rank = 1 THEN
            IF pkcnt = 0 OR pktype = 'PKEY_INTERNAL' THEN
                -- internal def
                v_constraint_name := v_constraintrec.constraint_name;
                v_constraint_def  := v_constraintrec.constraint_definition;
                v_table_ddl := v_table_ddl || '  ' -- note: two char spacer to start, to indent the column
                  || 'CONSTRAINT' || ' '
                  || v_constraint_name || ' '
                  || v_constraint_def
                  || ',' || E'\n';
            ELSE
              -- Issue#16 handle external PG def
              SELECT 'ALTER TABLE ONLY ' || in_schema || '.' || c.relname || ' ADD CONSTRAINT ' || r.conname || ' ' || pg_catalog.pg_get_constraintdef(r.oid, true) || ';' INTO v_pkey_def 
              FROM pg_catalog.pg_constraint r, pg_class c, pg_namespace n where r.conrelid = c.oid and  r.contype = 'p' and n.oid = r.connamespace and n.nspname = in_schema AND c.relname = in_table and r.conname = v_constraint_name;             
            END IF;
            IF bPartition THEN
              continue;
            END IF;
        ELSIF v_constraintrec.type_rank = 3 THEN
            -- handle foreign key constraints
            --Issue#22 fix: added FKEY_NONE check
            IF fktype = 'FKEYS_NONE' THEN
                -- skip
                continue;
            ELSIF fkcnt = 0 OR fktype = 'FKEYS_INTERNAL' THEN
                -- internal def
                v_table_ddl := v_table_ddl || '  ' -- note: two char spacer to start, to indent the column
                  || 'CONSTRAINT' || ' '
                  || v_constraint_name || ' '
                  || v_constraint_def
                  || ',' || E'\n';                
            ELSE
                -- external def
                SELECT 'ALTER TABLE ONLY ' || n.nspname || '.' || c2.relname || ' ADD CONSTRAINT ' || r.conname || ' ' || pg_catalog.pg_get_constraintdef(r.oid, true) || ';' INTO v_fkey_def 
  			        FROM pg_constraint r, pg_class c1, pg_namespace n, pg_class c2 where r.conrelid = c1.oid and  r.contype = 'f' and n.nspname = in_schema and n.oid = r.connamespace and r.conrelid = c2.oid and c2.relname = in_table;
                v_fkey_defs = v_fkey_defs || v_fkey_def || E'\n';
            END IF;
        ELSE
            -- handle all other constraints besides PKEY and FKEYS as internal defs by default
            v_table_ddl := v_table_ddl || '  ' -- note: two char spacer to start, to indent the column
              || 'CONSTRAINT' || ' '
              || v_constraint_name || ' '
              || v_constraint_def
              || ',' || E'\n';            
        END IF;
        if bVerbose THEN RAISE NOTICE 'constraint name=% constraint_def=%', v_constraint_name,v_constraint_def; END IF;
        constraintarr := constraintarr || v_constraintrec.constraint_name:: text;
  
      END LOOP;
    ELSE
      -- handle PG versions 11 and up
      -- Issue#20: Fix logic for external PKEY and FKEYS
      FOR v_constraintrec IN
        SELECT con.conname as constraint_name, con.contype as constraint_type,
          CASE
            WHEN con.contype = 'p' THEN 1 -- primary key constraint
            WHEN con.contype = 'u' THEN 2 -- unique constraint
            WHEN con.contype = 'f' THEN 3 -- foreign key constraint
            WHEN con.contype = 'c' THEN 4
            ELSE 5
          END as type_rank,
          pg_get_constraintdef(con.oid) as constraint_definition
        FROM pg_catalog.pg_constraint con JOIN pg_catalog.pg_class rel ON rel.oid = con.conrelid JOIN pg_catalog.pg_namespace nsp ON nsp.oid = connamespace
        WHERE nsp.nspname = in_schema AND rel.relname = in_table 
              --Issue#13 added this condition:
              AND con.conparentid = 0 
              ORDER BY type_rank
      LOOP
        v_constraint_name := v_constraintrec.constraint_name;
        v_constraint_def  := v_constraintrec.constraint_definition;
        IF v_constraintrec.type_rank = 1 THEN
            IF pkcnt = 0 OR pktype = 'PKEY_INTERNAL' THEN
                -- internal def
                v_constraint_name := v_constraintrec.constraint_name;
                v_constraint_def  := v_constraintrec.constraint_definition;
                v_table_ddl := v_table_ddl || '  ' -- note: two char spacer to start, to indent the column
                  || 'CONSTRAINT' || ' '
                  || v_constraint_name || ' '
                  || v_constraint_def
                  || ',' || E'\n';
            ELSE
              -- Issue#16 handle external PG def
              SELECT 'ALTER TABLE ONLY ' || in_schema || '.' || c.relname || ' ADD CONSTRAINT ' || r.conname || ' ' || pg_catalog.pg_get_constraintdef(r.oid, true) || ';' INTO v_pkey_def 
              FROM pg_catalog.pg_constraint r, pg_class c, pg_namespace n where r.conrelid = c.oid and  r.contype = 'p' and n.oid = r.connamespace and n.nspname = in_schema AND c.relname = in_table;              
            END IF;
            IF bPartition THEN
              continue;
            END IF;
        ELSIF v_constraintrec.type_rank = 3 THEN
            -- handle foreign key constraints
            --Issue#22 fix: added FKEY_NONE check
            IF fktype = 'FKEYS_NONE' THEN
                -- skip
                continue;            
            ELSIF fkcnt = 0 OR fktype = 'FKEYS_INTERNAL' THEN
                -- internal def
                v_table_ddl := v_table_ddl || '  ' -- note: two char spacer to start, to indent the column
                  || 'CONSTRAINT' || ' '
                  || v_constraint_name || ' '
                  || v_constraint_def
                  || ',' || E'\n';                
            ELSE
                -- external def
                SELECT 'ALTER TABLE ONLY ' || n.nspname || '.' || c2.relname || ' ADD CONSTRAINT ' || r.conname || ' ' || pg_catalog.pg_get_constraintdef(r.oid, true) || ';' INTO v_fkey_def 
  			        FROM pg_constraint r, pg_class c1, pg_namespace n, pg_class c2 where r.conrelid = c1.oid and  r.contype = 'f' and n.nspname = in_schema and n.oid = r.connamespace and r.conrelid = c2.oid and c2.relname = in_table and 
  			        r.conname = v_constraint_name and r.conparentid = 0;
                v_fkey_defs = v_fkey_defs || v_fkey_def || E'\n';
            END IF;
        ELSE
            -- handle all other constraints besides PKEY and FKEYS as internal defs by default
            v_table_ddl := v_table_ddl || '  ' -- note: two char spacer to start, to indent the column
              || 'CONSTRAINT' || ' '
              || v_constraint_name || ' '
              || v_constraint_def
              || ',' || E'\n';            
        END IF;
        if bVerbose THEN RAISE NOTICE 'constraint name=% constraint_def=%', v_constraint_name,v_constraint_def; END IF;
        constraintarr := constraintarr || v_constraintrec.constraint_name:: text;
  
       END LOOP;
    END IF;      
	
    -- drop the last comma before ending the create statement, which should be right before the carriage return character
    -- Issue#24: make sure the comma is there before removing it
    select substring(v_table_ddl, length(v_table_ddl) - 1, 1) INTO v_temp;
    IF v_temp = ',' THEN
        v_table_ddl = substr(v_table_ddl, 0, length(v_table_ddl) - 1) || E'\n';
    END IF;
    IF bVerbose THEN RAISE NOTICE '(3)tabledef so far: %', trim(v_table_ddl); END IF;

    -- ---------------------------------------------------------------------------
    -- at this point we have everything up to the last table-enclosing parenthesis
    -- ---------------------------------------------------------------------------
    IF bVerbose THEN RAISE NOTICE '(4)tabledef so far: %', v_table_ddl; END IF;

    -- See if this is an inheritance-based child table and finish up the table create.
    IF bPartition and bInheritance THEN
      -- Issue#11: handle parent schema
      -- v_table_ddl := v_table_ddl || ') INHERITS (' || in_schema || '.' || v_parent || ') ' || E'\n' || v_relopts || ' ' || v_tablespace || ';' || E'\n';
      IF v_parent_schema = '' OR v_parent_schema IS NULL THEN v_parent_schema = in_schema; END IF;
      v_table_ddl := v_table_ddl || ') INHERITS (' || v_parent_schema || '.' || v_parent || ') ' || E'\n' || v_relopts || ' ' || v_tablespace || ';' || E'\n';
    END IF;

    IF v_pgversion >= 100000 AND NOT bPartition and NOT bInheritance THEN
      -- See if this is a partitioned table (pg_class.relkind = 'p') and add the partitioned key 
      SELECT pg_get_partkeydef(c1.oid) as partition_key INTO v_partition_key FROM pg_class c1 JOIN pg_namespace n ON (n.oid = c1.relnamespace) LEFT JOIN pg_partitioned_table p ON (c1.oid = p.partrelid) 
      WHERE n.nspname = in_schema and n.oid = c1.relnamespace and c1.relname = in_table and c1.relkind = 'p';

      IF v_partition_key IS NOT NULL AND v_partition_key <> '' THEN
        -- add partition clause
        -- NOTE:  cannot specify default tablespace for partitioned relations
        -- v_table_ddl := v_table_ddl || ') PARTITION BY ' || v_partition_key || ' ' || v_tablespace || ';' || E'\n';  
        v_table_ddl := v_table_ddl || ') PARTITION BY ' || v_partition_key || ';' || E'\n';  
      ELSEIF v_relopts <> '' THEN
        v_table_ddl := v_table_ddl || ') ' || v_relopts || ' ' || v_tablespace || ';' || E'\n';  
      ELSE
        -- end the create definition
        v_table_ddl := v_table_ddl || ') ' || v_tablespace || ';' || E'\n';    
      END IF;  

    -- Issue#39: don't forget the tablespace!      
    ELSEIF v_pgversion < 100000 THEN
        -- end the create definition
        v_table_ddl := v_table_ddl || ') ' || v_tablespace || ';' || E'\n';            
    END IF;

    IF bVerbose THEN RAISE NOTICE '(5)tabledef so far: %', v_table_ddl; END IF;
    
    -- Add closing paren for regular tables
    -- IF NOT bPartition THEN
    -- v_table_ddl := v_table_ddl || ') ' || v_relopts || ' ' || v_tablespace || E';\n';  
    -- END IF;
    -- RAISE NOTICE 'ddlsofar3: %', v_table_ddl;

    -- Issue#27: add OWNER ACL OR ALL_ACLS info here if directed
    IF v_acl <> '' THEN
        v_table_ddl := v_table_ddl || v_acl || E'\n';    
    END IF;

    -- Issue#16 create the external PKEY def if indicated
    IF v_pkey_def <> '' THEN
        v_table_ddl := v_table_ddl || v_pkey_def || E'\n';    
    END IF;
   
    -- Issue#20
    IF v_fkey_defs <> '' THEN
	         v_table_ddl := v_table_ddl || v_fkey_defs || E'\n';    
    END IF;
   
    IF bVerbose THEN RAISE NOTICE '(6)tabledef so far: %', v_table_ddl; END IF;
   
    -- create indexes
    FOR v_indexrec IN
      SELECT indexdef, COALESCE(tablespace, 'pg_default') as tablespace, indexname FROM pg_indexes WHERE (schemaname, tablename) = (in_schema, in_table)
    LOOP
      -- RAISE NOTICE 'DEBUG6: indexname=%  indexdef=%', v_indexrec.indexname, v_indexrec.indexdef;             
      -- loop through constraints and skip ones already defined
      bSkip = False;
      FOREACH constraintelement IN ARRAY constraintarr
      LOOP 
         IF constraintelement = v_indexrec.indexname THEN
             -- RAISE NOTICE 'DEBUG7: skipping index, %', v_indexrec.indexname;
             bSkip = True;
             EXIT;
         END IF;
      END LOOP;   
      if bSkip THEN CONTINUE; END IF;
      
      -- Add IF NOT EXISTS clause so partition index additions will not be created if declarative partition in effect and index already created on parent
      v_indexrec.indexdef := REPLACE(v_indexrec.indexdef, 'CREATE INDEX', 'CREATE INDEX IF NOT EXISTS');
      -- Fix Issue#26: do it for unique/primary key indexes as well
      v_indexrec.indexdef := REPLACE(v_indexrec.indexdef, 'CREATE UNIQUE INDEX', 'CREATE UNIQUE INDEX IF NOT EXISTS');
            
      -- NOTE:  cannot specify default tablespace for partitioned relations
      IF v_partition_key IS NOT NULL AND v_partition_key <> '' THEN
          v_table_ddl := v_table_ddl || v_indexrec.indexdef || ';' || E'\n';
      ELSE
          -- Issue#25: see if partial index or not
          -- Issue#39: handle case-sensitive schemas
					-- select CASE WHEN i.indpred IS NOT NULL THEN True ELSE False END INTO v_partial 
					-- FROM pg_index i JOIN pg_class c1 ON (i.indexrelid = c1.oid) JOIN pg_class c2 ON (i.indrelid = c2.oid) 
					-- WHERE c1.relnamespace::regnamespace::text = in_schema AND c2.relnamespace::regnamespace::text = in_schema AND c2.relname = in_table AND c1.relname = v_indexrec.indexname; 
					select CASE WHEN i.indpred IS NOT NULL THEN True ELSE False END INTO v_partial 
					FROM pg_index i JOIN pg_class c1 ON (i.indexrelid = c1.oid) JOIN pg_class c2 ON (i.indrelid = c2.oid) 
					WHERE c1.relnamespace::regnamespace::text = quote_ident(in_schema) AND c2.relnamespace::regnamespace::text = c1.relnamespace::regnamespace::text AND c2.relname = in_table AND c1.relname = v_indexrec.indexname; 
					
          IF v_partial THEN
              -- Put tablespace def before WHERE CLAUSE
              v_temp = v_indexrec.indexdef;
              v_pos = POSITION(' WHERE ' IN v_temp);
              v_temp2 = SUBSTRING(v_temp, v_pos);
              v_temp  = SUBSTRING(v_temp, 1, v_pos);
              v_table_ddl := v_table_ddl || v_temp || ' TABLESPACE ' || v_indexrec.tablespace || v_temp2 || ';' || E'\n';              
          ELSE
              v_table_ddl := v_table_ddl || v_indexrec.indexdef || ' TABLESPACE ' || v_indexrec.tablespace || ';' || E'\n';
          END IF;
      END IF;
      
    END LOOP;
    IF bVerbose THEN RAISE NOTICE '(7)tabledef so far: %', v_table_ddl; END IF;

    -- Issue#20: added logic for table and column comments
    IF  cmtcnt > 0 THEN 
        FOR v_rec IN
          SELECT c.relname, 'COMMENT ON ' || CASE WHEN c.relkind in ('r','p') AND a.attname IS NULL THEN 'TABLE ' WHEN c.relkind in ('r','p') AND a.attname IS NOT NULL THEN 'COLUMN ' WHEN c.relkind = 'f' THEN 'FOREIGN TABLE ' 
                 -- Issue#140
                 -- WHEN c.relkind = 'm' THEN 'MATERIALIZED VIEW ' WHEN c.relkind = 'v' THEN 'VIEW ' WHEN c.relkind = 'i' THEN 'INDEX ' WHEN c.relkind = 'S' THEN 'SEQUENCE ' ELSE 'XX' END || n.nspname || '.' || 
                 WHEN c.relkind = 'm' THEN 'MATERIALIZED VIEW ' WHEN c.relkind = 'v' THEN 'VIEW ' WHEN c.relkind = 'i' THEN 'INDEX ' WHEN c.relkind = 'S' THEN 'SEQUENCE ' ELSE 'XX' END || quote_ident(n.nspname) || '.' ||                  
                 CASE WHEN c.relkind in ('r','p') AND a.attname IS NOT NULL THEN quote_ident(c.relname) || '.' || a.attname ELSE quote_ident(c.relname) END || ' IS '   || quote_literal(d.description) || ';' as ddl
	   	    FROM pg_class c JOIN pg_namespace n ON (n.oid = c.relnamespace) LEFT JOIN pg_description d ON (c.oid = d.objoid) LEFT JOIN pg_attribute a ON (c.oid = a.attrelid AND a.attnum > 0 and a.attnum = d.objsubid)
	   	    WHERE d.description IS NOT NULL AND n.nspname = in_schema AND c.relname = in_table ORDER BY 2 desc, ddl
        LOOP
            --RAISE NOTICE 'comments:%', v_rec.ddl;
            v_table_ddl = v_table_ddl || v_rec.ddl || E'\n';
        END LOOP;   
    END IF;
    IF bVerbose THEN RAISE NOTICE '(8)tabledef so far: %', v_table_ddl; END IF;
	
    IF trigtype = 'INCLUDE_TRIGGERS' THEN
	    -- Issue#14: handle multiple triggers for a table
      FOR v_trigrec IN
          select pg_get_triggerdef(t.oid, True) || ';' as triggerdef FROM pg_trigger t, pg_class c, pg_namespace n 
          WHERE n.nspname = in_schema and n.oid = c.relnamespace and c.relname = in_table and c.relkind = 'r' and t.tgrelid = c.oid and NOT t.tgisinternal
      LOOP
          v_table_ddl := v_table_ddl || v_trigrec.triggerdef;
          v_table_ddl := v_table_ddl || E'\n';          
          IF bVerbose THEN RAISE NOTICE 'triggerdef = %', v_trigrec.triggerdef; END IF;
      END LOOP;       	    
    END IF;
  
    IF bVerbose THEN RAISE NOTICE '(9)tabledef so far: %', v_table_ddl; END IF;
    -- add empty line
    v_table_ddl := v_table_ddl || E'\n';
    IF bVerbose THEN RAISE NOTICE '(10)tabledef so far: %', v_table_ddl; END IF;

    -- Issue#33 implementation follows
    IF showpartscnt = 1 THEN
        SELECT c.oid, pg_get_partkeydef(c.oid::pg_catalog.oid) INTO v_oid, v_partkeydef FROM pg_class c, pg_namespace n WHERE n.oid = c.relnamespace AND n.nspname = in_schema and c.relname = in_table;
        IF v_partkeydef IS NOT NULL THEN
            -- v_partinfo := 'Partition key: ' || v_partkeydef || E'\n' || 'Partitions:' || E'\n' ;
            v_partinfo := 'Partitions:' || E'\n' ;

            FOR v_rec IN
                SELECT c.oid::pg_catalog.regclass, c.relkind, inhdetachpending, pg_catalog.pg_get_expr(c.relpartbound, c.oid)
                FROM pg_catalog.pg_class c, pg_catalog.pg_inherits i WHERE c.oid = i.inhrelid AND i.inhparent = v_oid
                ORDER BY pg_catalog.pg_get_expr(c.relpartbound, c.oid) = 'DEFAULT', c.oid::pg_catalog.regclass::pg_catalog.text
            LOOP
                v_partinfo := v_partinfo || v_rec.oid || ' ' || v_rec.pg_get_expr || E'\n' ;
            END LOOP;
        END IF;
    END IF;
    IF v_partinfo <> '' THEN
        v_table_ddl = v_table_ddl || v_partinfo;
    END IF;

    -- reset search_path back to what it was
    -- Issue#29: add verbose info for searchpath stuff
    v_context = 'SEARCHPATH';
    IF search_path_old = '' THEN
      SELECT set_config('search_path', '', false) into v_temp;
      IF bVerbose THEN RAISE NOTICE 'SearchPath Cleanup: current searchpath=%', v_temp; END IF;
    ELSE
      IF bVerbose THEN RAISE NOTICE 'SearchPath Cleanup: resetting searchpath=%', search_path_old; END IF;
      EXECUTE 'SET search_path = ' || search_path_old;
    END IF;

    RETURN v_table_ddl;
	
    EXCEPTION
    WHEN others THEN
    BEGIN
      GET STACKED DIAGNOSTICS v_diag1 = MESSAGE_TEXT, v_diag2 = PG_EXCEPTION_DETAIL, v_diag3 = PG_EXCEPTION_HINT, v_diag4 = RETURNED_SQLSTATE, v_diag5 = PG_CONTEXT, v_diag6 = PG_EXCEPTION_CONTEXT;
      -- v_ret := 'line=' || v_diag6 || '. '|| v_diag4 || '. ' || v_diag1 || ' .' || v_diag2 || ' .' || v_diag3;

      -- put additional coding here if necessary
      IF v_context <> '' THEN
          v_ret := 'line=' || v_diag6 || '. '|| v_diag4 || '. ' || v_diag1 || '  context=' || v_context;      
          RAISE WARNING 'Search_path not reset correctly.  You may need to adjust it manually. %', v_ret;          
      ELSE
          v_ret := 'line=' || v_diag6 || '. '|| v_diag4 || '. ' || v_diag1;
          RAISE EXCEPTION '%', v_ret;          
      END IF;
       RETURN '';
    END;

  END;
$_$;


ALTER FUNCTION public.pg_get_tabledef(in_schema character varying, in_table character varying, _verbose boolean, VARIADIC arr public.tabledefs[]) OWNER TO postgres;

--
-- Name: preencher_campos_com_pesagem(); Type: FUNCTION; Schema: public; Owner: postgres
--

CREATE FUNCTION public.preencher_campos_com_pesagem() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
DECLARE
  peso_bruto INTEGER;
  nova_tara INTEGER;
  resíduo_pesagem VARCHAR;
BEGIN
  IF NEW.pesagem_id IS NOT NULL THEN
    SELECT pb, tara, resíduo INTO peso_bruto, nova_tara, resíduo_pesagem
    FROM pesagens
    WHERE id = NEW.pesagem_id;

    -- Calcular e atribuir a quantidade
    IF peso_bruto IS NOT NULL AND nova_tara IS NOT NULL THEN
      NEW.quantidade := peso_bruto - nova_tara;
    ELSE
      RAISE EXCEPTION 'Não foi possível calcular a quantidade: pb ou tara ausente na pesagem %', NEW.pesagem_id;
    END IF;

    -- Preencher o resíduo
    IF resíduo_pesagem IS NOT NULL THEN
      NEW."resíduo" := resíduo_pesagem;
    ELSE
      RAISE EXCEPTION 'O resíduo não está definido na pesagem %', NEW.pesagem_id;
    END IF;

    -- Definir unidade como kg
    NEW.unidade := 'kg';
  END IF;

  RETURN NEW;
END;
$$;


ALTER FUNCTION public.preencher_campos_com_pesagem() OWNER TO postgres;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: auth_group; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.auth_group (
    id integer NOT NULL,
    name character varying(150) NOT NULL
);


ALTER TABLE public.auth_group OWNER TO postgres;

--
-- Name: auth_group_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.auth_group ALTER COLUMN id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME public.auth_group_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: auth_group_permissions; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.auth_group_permissions (
    id bigint NOT NULL,
    group_id integer NOT NULL,
    permission_id integer NOT NULL
);


ALTER TABLE public.auth_group_permissions OWNER TO postgres;

--
-- Name: auth_group_permissions_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.auth_group_permissions ALTER COLUMN id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME public.auth_group_permissions_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: auth_permission; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.auth_permission (
    id integer NOT NULL,
    name character varying(255) NOT NULL,
    content_type_id integer NOT NULL,
    codename character varying(100) NOT NULL
);


ALTER TABLE public.auth_permission OWNER TO postgres;

--
-- Name: auth_permission_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.auth_permission ALTER COLUMN id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME public.auth_permission_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: auth_user; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.auth_user (
    id integer NOT NULL,
    password character varying(128) NOT NULL,
    last_login timestamp with time zone,
    is_superuser boolean NOT NULL,
    username character varying(150) NOT NULL,
    first_name character varying(150) NOT NULL,
    last_name character varying(150) NOT NULL,
    email character varying(254) NOT NULL,
    is_staff boolean NOT NULL,
    is_active boolean NOT NULL,
    date_joined timestamp with time zone NOT NULL
);


ALTER TABLE public.auth_user OWNER TO postgres;

--
-- Name: auth_user_groups; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.auth_user_groups (
    id bigint NOT NULL,
    user_id integer NOT NULL,
    group_id integer NOT NULL
);


ALTER TABLE public.auth_user_groups OWNER TO postgres;

--
-- Name: auth_user_groups_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.auth_user_groups ALTER COLUMN id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME public.auth_user_groups_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: auth_user_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.auth_user ALTER COLUMN id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME public.auth_user_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: auth_user_user_permissions; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.auth_user_user_permissions (
    id bigint NOT NULL,
    user_id integer NOT NULL,
    permission_id integer NOT NULL
);


ALTER TABLE public.auth_user_user_permissions OWNER TO postgres;

--
-- Name: auth_user_user_permissions_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.auth_user_user_permissions ALTER COLUMN id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME public.auth_user_user_permissions_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: cargas; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.cargas (
    id integer NOT NULL,
    "movimentação_id" integer NOT NULL,
    "resíduo" character varying(63),
    equipamento character varying(63),
    quantidade integer NOT NULL,
    unidade character(2) NOT NULL,
    pesagem_id integer,
    destino character varying(127) NOT NULL,
    CONSTRAINT carga_unidade_check CHECK (((unidade = 'kg'::bpchar) OR (unidade = 'un'::bpchar))),
    CONSTRAINT uma_carga CHECK (((("resíduo" IS NOT NULL) AND (equipamento IS NULL)) OR (("resíduo" IS NULL) AND (equipamento IS NOT NULL))))
);


ALTER TABLE public.cargas OWNER TO postgres;

--
-- Name: carga_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.carga_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.carga_id_seq OWNER TO postgres;

--
-- Name: carga_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.carga_id_seq OWNED BY public.cargas.id;


--
-- Name: classes_resíduos; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public."classes_resíduos" (
    id integer NOT NULL,
    classe character varying(31) NOT NULL,
    "descrição" character varying(255) NOT NULL
);


ALTER TABLE public."classes_resíduos" OWNER TO postgres;

--
-- Name: classes_resíduos_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public."classes_resíduos_id_seq"
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public."classes_resíduos_id_seq" OWNER TO postgres;

--
-- Name: classes_resíduos_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public."classes_resíduos_id_seq" OWNED BY public."classes_resíduos".id;


--
-- Name: django_admin_log; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.django_admin_log (
    id integer NOT NULL,
    action_time timestamp with time zone NOT NULL,
    object_id text,
    object_repr character varying(200) NOT NULL,
    action_flag smallint NOT NULL,
    change_message text NOT NULL,
    content_type_id integer,
    user_id integer NOT NULL,
    CONSTRAINT django_admin_log_action_flag_check CHECK ((action_flag >= 0))
);


ALTER TABLE public.django_admin_log OWNER TO postgres;

--
-- Name: django_admin_log_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.django_admin_log ALTER COLUMN id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME public.django_admin_log_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: django_content_type; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.django_content_type (
    id integer NOT NULL,
    app_label character varying(100) NOT NULL,
    model character varying(100) NOT NULL
);


ALTER TABLE public.django_content_type OWNER TO postgres;

--
-- Name: django_content_type_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.django_content_type ALTER COLUMN id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME public.django_content_type_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: django_migrations; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.django_migrations (
    id bigint NOT NULL,
    app character varying(255) NOT NULL,
    name character varying(255) NOT NULL,
    applied timestamp with time zone NOT NULL
);


ALTER TABLE public.django_migrations OWNER TO postgres;

--
-- Name: django_migrations_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.django_migrations ALTER COLUMN id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME public.django_migrations_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: django_session; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.django_session (
    session_key character varying(40) NOT NULL,
    session_data text NOT NULL,
    expire_date timestamp with time zone NOT NULL
);


ALTER TABLE public.django_session OWNER TO postgres;

--
-- Name: empresas; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.empresas (
    id integer NOT NULL,
    cnpj character varying(14) NOT NULL,
    "razão_social" character varying(127) NOT NULL,
    nome_fantasia character varying(127) NOT NULL,
    CONSTRAINT cnpj_ou_cpf CHECK (((char_length((cnpj)::text) = 11) OR (char_length((cnpj)::text) = 14))),
    CONSTRAINT empresas_cnpj_check CHECK (((cnpj)::text ~ '^[0-9]+$'::text))
);


ALTER TABLE public.empresas OWNER TO postgres;

--
-- Name: empresas_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.empresas_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.empresas_id_seq OWNER TO postgres;

--
-- Name: empresas_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.empresas_id_seq OWNED BY public.empresas.id;


--
-- Name: motoristas; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.motoristas (
    id integer NOT NULL,
    nome character varying(63),
    "abreviação" character varying(31),
    empresa character varying(127),
    ativo boolean DEFAULT true NOT NULL
);


ALTER TABLE public.motoristas OWNER TO postgres;

--
-- Name: motoristas_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.motoristas_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.motoristas_id_seq OWNER TO postgres;

--
-- Name: motoristas_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.motoristas_id_seq OWNED BY public.motoristas.id;


--
-- Name: movimentações; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public."movimentações" (
    id integer NOT NULL,
    data date DEFAULT CURRENT_DATE NOT NULL,
    origem character varying(127) NOT NULL,
    transporte character varying(127) NOT NULL,
    placa character(7),
    motorista character varying(63)
);


ALTER TABLE public."movimentações" OWNER TO postgres;

--
-- Name: movimentações_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public."movimentações_id_seq"
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public."movimentações_id_seq" OWNER TO postgres;

--
-- Name: movimentações_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public."movimentações_id_seq" OWNED BY public."movimentações".id;


--
-- Name: pesagens; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.pesagens (
    id integer NOT NULL,
    data date DEFAULT CURRENT_DATE NOT NULL,
    cliente character varying(80) NOT NULL,
    motorista character varying(50),
    placa character(7),
    "responsável" character varying(50),
    "resíduo" character varying(35),
    pb integer,
    tara integer,
    mtr character(12),
    os smallint,
    entrada boolean NOT NULL,
    "adição" character varying(63),
    CONSTRAINT pb_tara CHECK (((pb IS NOT NULL) OR (tara IS NOT NULL)))
);


ALTER TABLE public.pesagens OWNER TO postgres;

--
-- Name: pesagens_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.pesagens_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.pesagens_id_seq OWNER TO postgres;

--
-- Name: pesagens_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.pesagens_id_seq OWNED BY public.pesagens.id;


--
-- Name: resumo; Type: VIEW; Schema: public; Owner: postgres
--

CREATE VIEW public.resumo AS
 SELECT id,
    data,
    cliente,
    "resíduo",
    pb,
    tara,
    (pb - tara) AS pl,
        CASE
            WHEN (entrada = true) THEN 'Entrada'::text
            WHEN (entrada = false) THEN 'Saída'::text
            ELSE NULL::text
        END AS "movimentação"
   FROM public.pesagens
  ORDER BY id;


ALTER VIEW public.resumo OWNER TO postgres;

--
-- Name: resumohj; Type: VIEW; Schema: public; Owner: postgres
--

CREATE VIEW public.resumohj AS
 SELECT id,
    cliente,
    "resíduo",
    pb,
    tara,
    pl,
    "movimentação"
   FROM public.resumo
  WHERE (data = CURRENT_DATE);


ALTER VIEW public.resumohj OWNER TO postgres;

--
-- Name: resíduos; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public."resíduos" (
    id integer NOT NULL,
    nome character varying(63) NOT NULL,
    classe character varying(31),
    "estado_físico" character varying(31),
    "descrição" character varying(255),
    CONSTRAINT "resíduos_estado_físico_check" CHECK (((("estado_físico")::text = 'Sólido'::text) OR (("estado_físico")::text = 'Líquido'::text)))
);


ALTER TABLE public."resíduos" OWNER TO postgres;

--
-- Name: resíduos_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public."resíduos_id_seq"
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public."resíduos_id_seq" OWNER TO postgres;

--
-- Name: resíduos_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public."resíduos_id_seq" OWNED BY public."resíduos".id;


--
-- Name: taras; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.taras (
    id integer NOT NULL,
    placa character(7) NOT NULL,
    peso integer NOT NULL,
    equipamentos character varying(127) NOT NULL,
    data date DEFAULT CURRENT_DATE NOT NULL
);


ALTER TABLE public.taras OWNER TO postgres;

--
-- Name: taras_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.taras_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.taras_id_seq OWNER TO postgres;

--
-- Name: taras_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.taras_id_seq OWNED BY public.taras.id;


--
-- Name: tipos_equipamentos; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.tipos_equipamentos (
    id integer NOT NULL,
    nome character varying(63) NOT NULL
);


ALTER TABLE public.tipos_equipamentos OWNER TO postgres;

--
-- Name: tipos_equipamentos_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.tipos_equipamentos_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.tipos_equipamentos_id_seq OWNER TO postgres;

--
-- Name: tipos_equipamentos_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.tipos_equipamentos_id_seq OWNED BY public.tipos_equipamentos.id;


--
-- Name: tipos_veículos; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public."tipos_veículos" (
    id integer NOT NULL,
    nome character varying(63) NOT NULL
);


ALTER TABLE public."tipos_veículos" OWNER TO postgres;

--
-- Name: tipos_veículos_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public."tipos_veículos_id_seq"
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public."tipos_veículos_id_seq" OWNER TO postgres;

--
-- Name: tipos_veículos_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public."tipos_veículos_id_seq" OWNED BY public."tipos_veículos".id;


--
-- Name: veículos; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public."veículos" (
    id integer NOT NULL,
    placa character(7) NOT NULL,
    tipo character varying(31) NOT NULL,
    tara integer,
    tag character varying(15),
    dono character varying(127)
);


ALTER TABLE public."veículos" OWNER TO postgres;

--
-- Name: COLUMN "veículos".tara; Type: COMMENT; Schema: public; Owner: postgres
--

COMMENT ON COLUMN public."veículos".tara IS 'Última tara pesada, sem quipamentos ou algo que possa adcionar peso ao veículo';


--
-- Name: veículos_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public."veículos_id_seq"
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public."veículos_id_seq" OWNER TO postgres;

--
-- Name: veículos_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public."veículos_id_seq" OWNED BY public."veículos".id;


--
-- Name: cargas id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.cargas ALTER COLUMN id SET DEFAULT nextval('public.carga_id_seq'::regclass);


--
-- Name: classes_resíduos id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."classes_resíduos" ALTER COLUMN id SET DEFAULT nextval('public."classes_resíduos_id_seq"'::regclass);


--
-- Name: empresas id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.empresas ALTER COLUMN id SET DEFAULT nextval('public.empresas_id_seq'::regclass);


--
-- Name: motoristas id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.motoristas ALTER COLUMN id SET DEFAULT nextval('public.motoristas_id_seq'::regclass);


--
-- Name: movimentações id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."movimentações" ALTER COLUMN id SET DEFAULT nextval('public."movimentações_id_seq"'::regclass);


--
-- Name: pesagens id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.pesagens ALTER COLUMN id SET DEFAULT nextval('public.pesagens_id_seq'::regclass);


--
-- Name: resíduos id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."resíduos" ALTER COLUMN id SET DEFAULT nextval('public."resíduos_id_seq"'::regclass);


--
-- Name: taras id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.taras ALTER COLUMN id SET DEFAULT nextval('public.taras_id_seq'::regclass);


--
-- Name: tipos_equipamentos id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.tipos_equipamentos ALTER COLUMN id SET DEFAULT nextval('public.tipos_equipamentos_id_seq'::regclass);


--
-- Name: tipos_veículos id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."tipos_veículos" ALTER COLUMN id SET DEFAULT nextval('public."tipos_veículos_id_seq"'::regclass);


--
-- Name: veículos id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."veículos" ALTER COLUMN id SET DEFAULT nextval('public."veículos_id_seq"'::regclass);


--
-- Data for Name: auth_group; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.auth_group (id, name) FROM stdin;
\.


--
-- Data for Name: auth_group_permissions; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.auth_group_permissions (id, group_id, permission_id) FROM stdin;
\.


--
-- Data for Name: auth_permission; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.auth_permission (id, name, content_type_id, codename) FROM stdin;
1	Can add log entry	1	add_logentry
2	Can change log entry	1	change_logentry
3	Can delete log entry	1	delete_logentry
4	Can view log entry	1	view_logentry
5	Can add permission	2	add_permission
6	Can change permission	2	change_permission
7	Can delete permission	2	delete_permission
8	Can view permission	2	view_permission
9	Can add group	3	add_group
10	Can change group	3	change_group
11	Can delete group	3	delete_group
12	Can view group	3	view_group
13	Can add user	4	add_user
14	Can change user	4	change_user
15	Can delete user	4	delete_user
16	Can view user	4	view_user
17	Can add content type	5	add_contenttype
18	Can change content type	5	change_contenttype
19	Can delete content type	5	delete_contenttype
20	Can view content type	5	view_contenttype
21	Can add session	6	add_session
22	Can change session	6	change_session
23	Can delete session	6	delete_session
24	Can view session	6	view_session
25	Can add auth group	7	add_authgroup
26	Can change auth group	7	change_authgroup
27	Can delete auth group	7	delete_authgroup
28	Can view auth group	7	view_authgroup
29	Can add auth group permissions	8	add_authgrouppermissions
30	Can change auth group permissions	8	change_authgrouppermissions
31	Can delete auth group permissions	8	delete_authgrouppermissions
32	Can view auth group permissions	8	view_authgrouppermissions
33	Can add auth permission	9	add_authpermission
34	Can change auth permission	9	change_authpermission
35	Can delete auth permission	9	delete_authpermission
36	Can view auth permission	9	view_authpermission
37	Can add auth user	10	add_authuser
38	Can change auth user	10	change_authuser
39	Can delete auth user	10	delete_authuser
40	Can view auth user	10	view_authuser
41	Can add auth user groups	11	add_authusergroups
42	Can change auth user groups	11	change_authusergroups
43	Can delete auth user groups	11	delete_authusergroups
44	Can view auth user groups	11	view_authusergroups
45	Can add auth user user permissions	12	add_authuseruserpermissions
46	Can change auth user user permissions	12	change_authuseruserpermissions
47	Can delete auth user user permissions	12	delete_authuseruserpermissions
48	Can view auth user user permissions	12	view_authuseruserpermissions
49	Can add cargas	13	add_cargas
50	Can change cargas	13	change_cargas
51	Can delete cargas	13	delete_cargas
52	Can view cargas	13	view_cargas
53	Can add classes resduos	14	add_classesresduos
54	Can change classes resduos	14	change_classesresduos
55	Can delete classes resduos	14	delete_classesresduos
56	Can view classes resduos	14	view_classesresduos
57	Can add django admin log	15	add_djangoadminlog
58	Can change django admin log	15	change_djangoadminlog
59	Can delete django admin log	15	delete_djangoadminlog
60	Can view django admin log	15	view_djangoadminlog
61	Can add django content type	16	add_djangocontenttype
62	Can change django content type	16	change_djangocontenttype
63	Can delete django content type	16	delete_djangocontenttype
64	Can view django content type	16	view_djangocontenttype
65	Can add django migrations	17	add_djangomigrations
66	Can change django migrations	17	change_djangomigrations
67	Can delete django migrations	17	delete_djangomigrations
68	Can view django migrations	17	view_djangomigrations
69	Can add django session	18	add_djangosession
70	Can change django session	18	change_djangosession
71	Can delete django session	18	delete_djangosession
72	Can view django session	18	view_djangosession
73	Can add empresas	19	add_empresas
74	Can change empresas	19	change_empresas
75	Can delete empresas	19	delete_empresas
76	Can view empresas	19	view_empresas
77	Can add motoristas	20	add_motoristas
78	Can change motoristas	20	change_motoristas
79	Can delete motoristas	20	delete_motoristas
80	Can view motoristas	20	view_motoristas
81	Can add movimentaes	21	add_movimentaes
82	Can change movimentaes	21	change_movimentaes
83	Can delete movimentaes	21	delete_movimentaes
84	Can view movimentaes	21	view_movimentaes
85	Can add pesagens	22	add_pesagens
86	Can change pesagens	22	change_pesagens
87	Can delete pesagens	22	delete_pesagens
88	Can view pesagens	22	view_pesagens
89	Can add resduos	23	add_resduos
90	Can change resduos	23	change_resduos
91	Can delete resduos	23	delete_resduos
92	Can view resduos	23	view_resduos
93	Can add taras	24	add_taras
94	Can change taras	24	change_taras
95	Can delete taras	24	delete_taras
96	Can view taras	24	view_taras
97	Can add tipos equipamentos	25	add_tiposequipamentos
98	Can change tipos equipamentos	25	change_tiposequipamentos
99	Can delete tipos equipamentos	25	delete_tiposequipamentos
100	Can view tipos equipamentos	25	view_tiposequipamentos
101	Can add veculos	26	add_veculos
102	Can change veculos	26	change_veculos
103	Can delete veculos	26	delete_veculos
104	Can view veculos	26	view_veculos
105	Can add tipos veculos	27	add_tiposveculos
106	Can change tipos veculos	27	change_tiposveculos
107	Can delete tipos veculos	27	delete_tiposveculos
108	Can view tipos veculos	27	view_tiposveculos
109	Can add classe residuo	28	add_classeresiduo
110	Can change classe residuo	28	change_classeresiduo
111	Can delete classe residuo	28	delete_classeresiduo
112	Can view classe residuo	28	view_classeresiduo
\.


--
-- Data for Name: auth_user; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.auth_user (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined) FROM stdin;
1	pbkdf2_sha256$1000000$mQFFotow1v0A5HwqLzPaWu$ciZuDt0VA5wWblL1+P3MzKjq93WuXiFc3edrAKsdxeY=	2026-08-24 11:49:17.086924-03	t	kgrbalanca				t	t	2025-07-03 14:21:42.024887-03
\.


--
-- Data for Name: auth_user_groups; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.auth_user_groups (id, user_id, group_id) FROM stdin;
\.


--
-- Data for Name: auth_user_user_permissions; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.auth_user_user_permissions (id, user_id, permission_id) FROM stdin;
\.


--
-- Data for Name: cargas; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.cargas (id, "movimentação_id", "resíduo", equipamento, quantidade, unidade, pesagem_id, destino) FROM stdin;
1	1	Misto	\N	2470	kg	52	KGR - Base Matriz
2	1	Cinzas	\N	1860	kg	53	KGR - Base Matriz
4	3	Misto	\N	1050	kg	55	KGR - Base Matriz
5	4	Misto	\N	1250	kg	56	KGR - Base Matriz
6	5	Baterias	\N	740	kg	58	KGR - Base Matriz
9	7	Misto	\N	200	kg	62	KGR - Base Matriz
10	7	Plástico	\N	40	kg	63	KGR - Base Matriz
11	8	Misto de CSAO	\N	590	kg	65	KGR - Base Matriz
12	9	Misto	\N	210	kg	66	KGR - Base Matriz
13	10	Misto	\N	490	kg	67	KGR - Base Matriz
14	11	Papelão	\N	40	kg	68	KGR - Base Matriz
15	11	Misto	\N	580	kg	69	KGR - Base Matriz
17	13	Papelão	\N	2940	kg	73	KGR - Base Matriz
19	15	Plástico	\N	70	kg	75	KGR - Base Matriz
21	15	Misto	\N	740	kg	78	KGR - Base Matriz
22	15	Papelão	\N	410	kg	79	KGR - Base Matriz
24	17	Misto	\N	490	kg	80	KGR - Base Matriz
25	18	Misto	\N	1310	kg	82	KGR - Base Matriz
27	18	Borracha Industrial	\N	540	kg	86	KGR - Base Matriz
28	19	Misto	\N	140	kg	84	KGR - Base Matriz
29	20	Misto	\N	1300	kg	87	KGR - Base Matriz
32	23	Misto	\N	650	kg	90	KGR - Base Matriz
35	26	Papelão	\N	240	kg	94	KGR - Base Matriz
36	27	Misto	\N	40	kg	95	KGR - Base Matriz
38	29	RCC	\N	4390	kg	97	KGR - Base Matriz
40	31	Misto	\N	620	kg	99	KGR - Base Matriz
43	34	Misto	\N	210	kg	103	KGR - Base Matriz
44	34	Sucata Eletrônica	\N	570	kg	104	KGR - Base Matriz
49	38	Misto	\N	330	kg	109	KGR - Base Matriz
50	39	RCC	\N	9530	kg	110	KGR - Base Matriz
51	39	RCC	\N	3590	kg	111	KGR - Base Matriz
52	40	Misto	\N	630	kg	112	KGR - Base Matriz
53	41	Misto	\N	3100	kg	113	KGR - Base Matriz
54	42	Misto	\N	130	kg	114	KGR - Base Matriz
55	43	Misto	\N	1090	kg	115	KGR - Base Matriz
56	44	Misto de CSAO	\N	1030	kg	116	KGR - Base Matriz
8	6	Papelão	\N	430	kg	61	KGR - Base Matriz
3	2	Madeira	\N	2620	kg	54	KGR - Pátio 2
16	12	Madeira	\N	1620	kg	70	KGR - Pátio 2
18	14	Madeira	\N	230	kg	74	KGR - Pátio 2
20	15	Madeira	\N	280	kg	77	KGR - Pátio 2
23	16	Madeira	\N	270	kg	76	KGR - Pátio 2
26	18	Madeira	\N	950	kg	83	KGR - Pátio 2
30	21	Madeira	\N	2650	kg	88	KGR - Pátio 2
31	22	Madeira	\N	1280	kg	89	KGR - Pátio 2
39	30	Madeira	\N	510	kg	98	KGR - Pátio 2
41	32	Madeira	\N	2500	kg	100	KGR - Pátio 2
46	36	Madeira	\N	390	kg	106	KGR - Pátio 2
57	45	Madeira	\N	1890	kg	118	KGR - Pátio 2
58	46	Misto de CSAO	\N	840	kg	119	KGR - Base Matriz
7	5	Perigosos	\N	2370	kg	59	KGR - Base Matriz
33	24	Perigosos	\N	1820	kg	92	KGR - Base Matriz
34	25	Perigosos	\N	1930	kg	93	KGR - Base Matriz
37	28	Perigosos	\N	530	kg	96	KGR - Base Matriz
42	33	Perigosos	\N	2670	kg	102	KGR - Base Matriz
45	35	Perigosos	\N	390	kg	105	KGR - Base Matriz
47	37	Perigosos	\N	800	kg	107	KGR - Base Matriz
48	38	Perigosos	\N	1090	kg	108	KGR - Base Matriz
\.


--
-- Data for Name: classes_resíduos; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public."classes_resíduos" (id, classe, "descrição") FROM stdin;
2	II	Resíduos não perigosos mistos ou não especificados.
4	II B	Resíduos não perigosos e inertes, ou seja, não são biodegradáveis, inflamáveis ou solúveis em água.
3	II A	Resíduos não perigosos e não inertes, isto é, tem características como biodegradabilidade, combustibilidade ou solubilidade em água.
1	I	Substâncias perigosas que apresentam risco para o meio ambiente ou para quem as manuseia.
\.


--
-- Data for Name: django_admin_log; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.django_admin_log (id, action_time, object_id, object_repr, action_flag, change_message, content_type_id, user_id) FROM stdin;
1	2025-07-03 15:54:08.492792-03	64	Pesagens object (64)	1	[{"added": {}}]	22	1
2	2025-07-03 15:54:36.849793-03	64	Pesagens object (64)	3		22	1
3	2025-07-03 16:00:31.789138-03	29	Posto Alex	1	[{"added": {}}]	19	1
4	2025-07-03 16:03:05.867135-03	65	Pesagens object (65)	1	[{"added": {}}]	22	1
5	2025-07-03 16:43:50.730088-03	2	TiposEquipamentos object (2)	1	[{"added": {}}]	25	1
6	2025-07-04 10:20:46.569673-03	66	#66	1	[{"added": {}}]	22	1
7	2025-07-04 14:12:12.541678-03	67	#67	1	[{"added": {}}]	22	1
8	2025-07-04 14:44:29.752131-03	62	#62	2	[{"changed": {"fields": ["Os"]}}]	22	1
9	2025-07-04 14:45:16.810728-03	63	#63	2	[{"changed": {"fields": ["Os"]}}]	22	1
10	2025-07-04 14:46:00.750831-03	54	#54	2	[{"changed": {"fields": ["Os"]}}]	22	1
11	2025-07-04 16:06:44.14564-03	1	Classe I	2	[]	14	1
12	2025-07-04 16:30:31.848172-03	30	Traterra	1	[{"added": {}}]	19	1
13	2025-07-04 16:31:47.075485-03	68	#68	1	[{"added": {}}]	22	1
14	2025-07-04 16:33:16.229248-03	69	#69	1	[{"added": {}}]	22	1
15	2025-07-04 17:38:26.410718-03	19	madeira	1	[{"added": {}}]	23	1
16	2025-07-04 17:38:48.531647-03	19	madeira	3		23	1
17	2025-07-04 17:57:00.071902-03	54	#54	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
18	2025-07-04 18:31:24.29681-03	70	#70	1	[{"added": {}}]	22	1
19	2025-07-07 09:39:54.455084-03	17	2025-07-04 - JBH0E45 - 13260 Kg	1	[{"added": {}}]	24	1
20	2025-07-07 09:41:38.524163-03	9	JUQ7J53	2	[{"changed": {"fields": ["Dono"]}}]	26	1
21	2025-07-07 09:42:31.864089-03	3	Classe II A	2	[{"changed": {"fields": ["Descri\\u00e7\\u00e3o"]}}]	14	1
22	2025-07-07 09:43:06.817717-03	1	Classe I	2	[{"changed": {"fields": ["Descri\\u00e7\\u00e3o"]}}]	14	1
23	2025-07-07 15:22:09.809946-03	71	#71	1	[{"added": {}}]	22	1
24	2025-07-07 15:24:19.686125-03	71	#71	3		22	1
25	2025-07-07 15:31:02.924824-03	72	#72	1	[{"added": {}}]	22	1
26	2025-07-07 15:48:39.39563-03	72	#72	2	[{"changed": {"fields": ["Entrada"]}}]	22	1
27	2025-07-07 15:54:28.163797-03	73	#73	1	[{"added": {}}]	22	1
28	2025-07-07 16:50:26.839739-03	31	Esco	1	[{"added": {}}]	19	1
29	2025-07-07 16:54:54.824999-03	74	#74	1	[{"added": {}}]	22	1
30	2025-07-07 17:23:40.502837-03	75	#75	1	[{"added": {}}]	22	1
31	2025-07-07 17:53:34.140951-03	13	Júlio Ranilo Santos Morais	1	[{"added": {}}]	20	1
32	2025-07-07 17:55:40.012367-03	32	Armac	1	[{"added": {}}]	19	1
33	2025-07-07 17:56:34.57627-03	76	#76	1	[{"added": {}}]	22	1
34	2025-07-07 17:58:21.437184-03	74	#74	2	[{"changed": {"fields": ["Motorista"]}}]	22	1
35	2025-07-07 17:59:03.294028-03	74	#74	2	[{"changed": {"fields": ["Os"]}}]	22	1
36	2025-07-07 18:03:09.61236-03	77	#77	1	[{"added": {}}]	22	1
37	2025-07-07 18:05:25.006115-03	78	#78	1	[{"added": {}}]	22	1
38	2025-07-07 18:07:55.574082-03	79	#79	1	[{"added": {}}]	22	1
39	2025-07-08 08:46:53.416527-03	80	#80	1	[{"added": {}}]	22	1
40	2025-07-08 08:48:59.183293-03	76	#76	2	[{"changed": {"fields": ["Os"]}}]	22	1
41	2025-07-08 08:49:37.746403-03	70	#70	2	[{"changed": {"fields": ["Os"]}}]	22	1
42	2025-07-08 11:37:02.108956-03	8	8 (KGR - Base Matriz) - (KGR - Pátio 2)	2	[{"changed": {"fields": ["Origem"]}}]	21	1
43	2025-07-08 11:38:58.963591-03	8	8 (Geominas) - (KGR - Pátio 2)	2	[{"changed": {"fields": ["Origem"]}}]	21	1
44	2025-07-08 15:38:51.246704-03	14	Leandro Alves Araújo	1	[{"added": {}}]	20	1
45	2025-07-08 15:38:59.721699-03	16	#16	2	[{"changed": {"fields": ["Motorista"]}}]	22	1
46	2025-07-08 16:14:53.828799-03	20	Borracha Industrial	1	[{"added": {}}]	23	1
47	2025-07-08 16:15:30.280647-03	81	#81	1	[{"added": {}}]	22	1
48	2025-07-08 16:16:33.247458-03	82	#82	1	[{"added": {}}]	22	1
49	2025-07-08 16:17:05.248931-03	83	#83	1	[{"added": {}}]	22	1
50	2025-07-08 16:17:13.778879-03	83	#83	2	[]	22	1
51	2025-07-08 16:32:34.097344-03	81	#81	2	[{"changed": {"fields": ["Tara", "Respons\\u00e1vel", "Os"]}}]	22	1
52	2025-07-08 16:35:43.293363-03	82	#82	2	[{"changed": {"fields": ["Res\\u00edduo", "Pb", "Tara"]}}]	22	1
53	2025-07-08 16:39:19.873629-03	83	#83	2	[{"changed": {"fields": ["Res\\u00edduo", "Pb", "Tara"]}}]	22	1
54	2025-07-08 16:58:40.515074-03	5	5 (Geominas) - (KGR - Base Matriz)	2	[{"added": {"name": "cargas", "object": "#14 - 740 kg"}}]	21	1
55	2025-07-08 17:04:17.783585-03	82	#82	2	[{"changed": {"fields": ["Tara"]}}]	22	1
56	2025-07-08 17:04:45.08879-03	83	#83	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
57	2025-07-08 17:13:57.263653-03	33	Giya	1	[{"added": {}}]	19	1
58	2025-07-08 17:14:41.84282-03	84	#84	1	[{"added": {}}]	22	1
59	2025-07-08 17:14:59.008346-03	85	#85	1	[{"added": {}}]	22	1
60	2025-07-08 17:15:34.486143-03	85	#85	3		22	1
61	2025-07-08 17:44:27.454875-03	84	#84	2	[{"changed": {"fields": ["Tara"]}}]	22	1
62	2025-07-08 17:47:51.425997-03	5	5 (Geominas) - (KGR - Base Matriz)	2	[{"deleted": {"name": "cargas", "object": "#None - 740 kg"}}]	21	1
63	2025-07-08 18:05:34.327717-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	1	[{"added": {}}]	21	1
64	2025-07-08 18:05:49.896582-03	81	#81	2	[{"changed": {"fields": ["Movimenta\\u00e7\\u00e3o"]}}]	22	1
65	2025-07-08 18:07:09.790838-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[{"deleted": {"name": "pesagens", "object": "#None"}}]	21	1
66	2025-07-08 18:09:09.198228-03	86	#86	1	[{"added": {}}]	22	1
67	2025-07-09 10:30:33.554848-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[{"changed": {"fields": ["pesagens"]}}]	21	1
68	2025-07-09 10:32:16.877662-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[{"changed": {"fields": ["pesagens"]}}]	21	1
69	2025-07-09 10:32:58.480015-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[{"changed": {"fields": ["pesagens"]}}]	21	1
70	2025-07-09 10:33:31.034586-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[{"changed": {"fields": ["pesagens"]}}]	21	1
71	2025-07-09 10:33:56.96287-03	86	(#86) - (2025-07-08) - (Sotreq - Canaã) - (Borracha Industrial) (540)	2	[{"changed": {"fields": ["Movimenta\\u00e7\\u00e3o"]}}]	22	1
72	2025-07-09 10:34:34.215731-03	86	(#86) - (2025-07-08) - (Sotreq - Canaã) - (Borracha Industrial) (540)	2	[{"changed": {"fields": ["Movimenta\\u00e7\\u00e3o"]}}]	22	1
73	2025-07-09 10:39:34.094666-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[{"changed": {"fields": ["pesagens"]}}]	21	1
74	2025-07-09 10:41:00.868111-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[{"changed": {"fields": ["pesagens"]}}]	21	1
75	2025-07-09 10:47:00.989514-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[{"changed": {"fields": ["pesagens"]}}]	21	1
76	2025-07-09 10:50:13.399116-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[{"changed": {"fields": ["pesagens"]}}]	21	1
77	2025-07-09 10:57:43.739467-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[{"changed": {"fields": ["pesagens"]}}]	21	1
78	2025-07-09 11:03:52.168538-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[{"changed": {"fields": ["pesagens"]}}]	21	1
79	2025-07-09 11:09:08.016307-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[{"changed": {"fields": ["pesagens"]}}]	21	1
80	2025-07-09 11:09:35.33255-03	5	5 (Geominas) - (KGR - Base Matriz)	2	[{"changed": {"fields": ["pesagens"]}}]	21	1
81	2025-07-09 11:21:00.086105-03	87	(#87) - (2025-07-09) - (Civil Master) - (Misto) (1300)	1	[{"added": {}}]	22	1
82	2025-07-09 11:22:04.539409-03	88	(#88) - (2025-07-09) - (Sotreq - Parauapebas) - (Madeira) (2650)	1	[{"added": {}}]	22	1
83	2025-07-09 11:22:12.745462-03	87	(#87) - (2025-07-09) - (Civil Master) - (Misto) (1300)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
84	2025-07-09 11:27:23.390424-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[{"changed": {"fields": ["pesagens"]}}]	21	1
85	2025-07-09 11:28:59.582442-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[]	21	1
86	2025-07-09 11:33:57.542423-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[{"changed": {"fields": ["pesagens"]}}]	21	1
87	2025-07-09 11:41:09.044876-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[{"changed": {"fields": ["pesagens"]}}]	21	1
88	2025-07-09 11:41:28.428447-03	88	(#88) - (2025-07-09) - (Sotreq - Parauapebas) - (Madeira) (2650)	2	[{"changed": {"fields": ["Movimenta\\u00e7\\u00e3o"]}}]	22	1
89	2025-07-09 11:42:35.17245-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[{"changed": {"fields": ["pesagens"]}}]	21	1
90	2025-07-09 11:42:49.039803-03	88	(#88) - (2025-07-09) - (Sotreq - Parauapebas) - (Madeira) (2650)	2	[{"changed": {"fields": ["Movimenta\\u00e7\\u00e3o"]}}]	22	1
91	2025-07-09 11:44:59.644925-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[{"changed": {"fields": ["pesagens"]}}]	21	1
92	2025-07-09 11:45:36.853355-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[{"changed": {"fields": ["pesagens"]}}]	21	1
93	2025-07-09 11:48:08.274018-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[{"changed": {"fields": ["pesagens"]}}]	21	1
94	2025-07-09 11:53:50.513588-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[{"changed": {"fields": ["pesagens"]}}]	21	1
95	2025-07-09 11:56:18.04461-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[{"changed": {"fields": ["pesagens"]}}]	21	1
96	2025-07-09 14:27:41.488897-03	18	2025-07-09 - JBH0E45 - 12870 Kg	1	[{"added": {}}]	24	1
97	2025-07-09 14:38:39.361203-03	34	Vale - Salobo	1	[{"added": {}}]	19	1
98	2025-07-09 14:39:26.119821-03	89	(#89) - (2025-07-09) - (Vale - Salobo) - (Madeira) (11210)	1	[{"added": {}}]	22	1
99	2025-07-09 14:44:47.929997-03	89	(#89) - (2025-07-09) - (Vale - Salobo) - (Madeira) (1280)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
100	2025-07-09 14:50:30.380993-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[{"changed": {"fields": ["pesagens"]}}]	21	1
101	2025-07-09 15:00:53.758876-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[{"changed": {"fields": ["pesagens"]}}]	21	1
102	2025-07-09 16:39:10.957449-03	35	State Grid	1	[{"added": {}}]	19	1
103	2025-07-09 16:40:08.149463-03	90	(#90) - (2025-07-09) - (State Grid) - (Misto) (650)	1	[{"added": {}}]	22	1
104	2025-07-09 16:52:12.168838-03	91	(#91) - (2025-07-09) - (Litucera) - (Perigosos) (11470)	1	[{"added": {}}]	22	1
105	2025-07-09 17:03:55.105914-03	92	(#92) - (2025-07-09) - (FLSmidth) - (Perigosos) (1820)	1	[{"added": {}}]	22	1
106	2025-07-09 17:05:09.926905-03	91	(#91) - (2025-07-09) - (VIX Ambiental) - (Perigosos) (11470)	2	[{"changed": {"fields": ["Cliente"]}}]	22	1
107	2025-07-09 17:28:32.902727-03	93	(#93) - (2025-07-09) - (Sandvik) - (Perigosos) (1930)	1	[{"added": {}}]	22	1
108	2025-07-10 09:37:01.486906-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[{"changed": {"fields": ["pesagens"]}}]	21	1
109	2025-07-10 09:37:59.893829-03	10	10 (Sandvik) - (KGR - Base Matriz)	1	[{"added": {}}]	21	1
110	2025-07-10 09:38:15.61837-03	10	10 (Sandvik) - (KGR - Base Matriz)	3		21	1
111	2025-07-10 10:24:42.354141-03	94	(#94) - (2025-07-10) - (Epiroc) - (Papelão) (240)	1	[{"added": {}}]	31	1
112	2025-07-10 10:49:33.044188-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[{"changed": {"fields": ["pesagens"]}}]	32	1
113	2025-07-10 10:53:57.884276-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[{"changed": {"fields": ["pesagens"]}}]	32	1
114	2025-07-10 10:58:31.015011-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[{"changed": {"fields": ["pesagens"]}}]	32	1
115	2025-07-10 11:00:02.837083-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[{"changed": {"fields": ["pesagens"]}}]	32	1
116	2025-07-10 11:43:25.607374-03	36	Canopus Veúculos	1	[{"added": {}}]	33	1
117	2025-07-10 11:44:03.019497-03	95	(#95) - (2025-07-10) - (Canopus Veúculos) - (Misto) (40)	1	[{"added": {}}]	31	1
118	2025-07-10 14:35:01.343088-03	96	(#96) - (2025-07-10) - (Geosol) - (Perigosos) (530)	1	[{"added": {}}]	31	1
119	2025-07-10 16:04:44.147627-03	97	(#97) - (2025-07-10) - (Esco) - (RCC) (4470)	1	[{"added": {}}]	31	1
120	2025-07-10 16:24:53.755093-03	97	(#97) - (2025-07-10) - (Esco) - (RCC) (4390)	2	[{"changed": {"fields": ["Tara"]}}]	31	1
121	2025-07-10 16:30:42.748133-03	98	(#98) - (2025-07-10) - (Vale - Salobo) - (Madeira) (510)	1	[{"added": {}}]	31	1
122	2025-07-10 17:22:18.646932-03	36	Canopus Veículos	2	[{"changed": {"fields": ["Nome fantasia"]}}]	33	1
123	2025-07-10 17:35:43.18684-03	97	(#97) - (2025-07-10) - (Esco) - (RCC) (4390)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	31	1
124	2025-07-10 18:01:00.956258-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[{"changed": {"fields": ["pesagens"]}}]	32	1
125	2025-07-10 18:01:43.068405-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[{"changed": {"fields": ["pesagens"]}}]	32	1
126	2025-07-10 18:02:11.763787-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[{"changed": {"fields": ["pesagens"]}}]	32	1
127	2025-07-10 18:02:48.432523-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[]	32	1
128	2025-07-10 18:02:53.576262-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[{"changed": {"fields": ["pesagens"]}}]	32	1
129	2025-07-10 18:06:19.944316-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[{"changed": {"fields": ["pesagens"]}}]	32	1
130	2025-07-10 18:13:03.530907-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[]	32	1
131	2025-07-10 18:15:11.598745-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[{"changed": {"fields": ["pesagens"]}}]	32	1
132	2025-07-10 18:17:10.484932-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[]	32	1
133	2025-07-10 18:21:50.934685-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[]	32	1
134	2025-07-10 18:22:04.702915-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[]	32	1
135	2025-07-10 18:22:16.162586-03	9	9 (Sotreq - Canaã) - (KGR - Base Matriz)	2	[]	32	1
136	2025-07-11 09:53:03.72659-03	99	(#99) - (2025-07-11) - (FLSmidth) - (Misto) (620)	1	[{"added": {}}]	31	1
137	2025-07-11 09:54:40.198031-03	100	(#100) - (2025-07-11) - (Sotreq - Parauapebas) - (Madeira) (2500)	1	[{"added": {}}]	31	1
138	2025-07-11 10:46:07.949487-03	101	(#101) - (2025-07-11) - (Litucera) - (Misto) (7840)	1	[{"added": {}}]	31	1
1842	2026-02-25 16:25:09.571607-03	57	Juliano C. P. Alves	1	[{"added": {}}]	20	1
139	2025-07-11 11:19:42.729037-03	101	(#101) - (2025-07-11) - (Litucera) - (Misto) (7370)	2	[{"changed": {"fields": ["Tara"]}}]	31	1
140	2025-07-11 15:53:04.199669-03	11	11 (Sotreq - Parauapebas)S)	1	[{"added": {}}]	32	1
141	2025-07-11 16:02:12.787294-03	9	9 (Sotreq - Canaã)	2	[]	32	1
142	2025-07-11 16:02:19.850936-03	9	9 (Sotreq - Canaã)	2	[]	32	1
143	2025-07-11 16:24:28.08759-03	102	(#102) - (2025-07-11) - (Esco) - (Perigosos) (2670)	1	[{"added": {}}]	31	1
144	2025-07-11 16:26:23.627472-03	19	2025-07-11 - SCA9I45 - 6650 Kg	1	[{"added": {}}]	30	1
145	2025-07-11 16:26:37.205849-03	19	2025-07-11 - SCA9I45 - 6650 Kg	2	[{"changed": {"fields": ["Equipamentos"]}}]	30	1
146	2025-07-11 16:27:36.267175-03	20	2025-07-11 - RWZ9B70 - 12640 Kg	1	[{"added": {}}]	30	1
147	2025-07-11 16:32:21.419825-03	21	2025-07-11 - NSZ4472 - 9440 Kg	1	[{"added": {}}]	30	1
148	2025-07-11 16:33:06.178384-03	22	2025-07-10 - NSZ4472 - 10110 Kg	1	[{"added": {}}]	30	1
149	2025-07-11 16:33:28.394994-03	23	2025-07-10 - RWW7D96 - 12590 Kg	1	[{"added": {}}]	30	1
150	2025-07-11 16:37:05.445651-03	22	2025-07-10 - NSZ4472 - 10110 Kg	2	[{"changed": {"fields": ["Equipamentos"]}}]	30	1
151	2025-07-11 16:38:42.272524-03	24	2025-07-10 - RWW7D96 - 12510 Kg	1	[{"added": {}}]	30	1
152	2025-07-11 16:39:32.32888-03	25	2025-07-10 - RWW7D96 - 12900 Kg	1	[{"added": {}}]	30	1
153	2025-07-11 16:40:26.209843-03	26	2025-07-09 - SCA9I45 - 6610 Kg	1	[{"added": {}}]	30	1
154	2025-07-11 16:42:27.471919-03	27	2025-07-09 - JBH0E45 - 13350 Kg	1	[{"added": {}}]	30	1
155	2025-07-11 16:43:55.992436-03	28	2025-07-09 - RWW7D96 - 12370 Kg	1	[{"added": {}}]	30	1
156	2025-07-11 16:44:44.672642-03	29	2025-07-09 - NSZ4472 - 9930 Kg	1	[{"added": {}}]	30	1
157	2025-07-14 14:18:53.686554-03	103	(#103) - (2025-07-14) - (OZ - Antas Norte) - (Misto) (210)	1	[{"added": {}}]	31	1
158	2025-07-14 14:20:48.068517-03	21	Sucata Eletrônica	1	[{"added": {}}]	35	1
159	2025-07-14 14:21:33.977643-03	104	(#104) - (2025-07-14) - (OZ - Antas Norte) - (Sucata Eletrônica) (570)	1	[{"added": {}}]	31	1
160	2025-07-14 14:22:54.541588-03	105	(#105) - (2025-07-14) - (Sotreq - Parauapebas) - (Perigosos) (390)	1	[{"added": {}}]	31	1
161	2025-07-14 14:24:06.228595-03	106	(#106) - (2025-07-14) - (Esco) - (Madeira) (390)	1	[{"added": {}}]	31	1
162	2025-07-14 14:27:55.140399-03	104	(#104) - (2025-07-14) - (OZ - Antas Norte) - (Sucata Eletrônica) (570)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	31	1
163	2025-07-14 15:00:18.74369-03	5	Classe 3	1	[{"added": {}}]	36	1
164	2025-07-14 15:00:25.372837-03	5	Classe 3	3		36	1
165	2025-07-14 15:28:05.508755-03	14	14 (Esco)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#18 - 1 kg"}}]	32	1
166	2025-07-14 15:29:00.253938-03	14	14 (Esco)	2	[]	32	1
167	2025-07-14 15:32:05.666495-03	14	14 (Esco)	2	[{"deleted": {"name": "Carga", "object": "#None - 390 kg"}}]	32	1
168	2025-07-14 16:56:05.249805-03	107	(#107) - (2025-07-14) - (Plangecon) - (Perigosos) (800)	1	[{"added": {}}]	22	1
169	2025-07-14 17:02:28.256982-03	14	14 (Esco)	2	[{"added": {"name": "Carga", "object": "#19 - 0 kg"}}]	21	1
170	2025-07-14 17:07:59.618491-03	14	14 (Esco)	2	[{"deleted": {"name": "Carga", "object": "#None - 800 kg"}}]	21	1
171	2025-07-14 17:27:09.822458-03	23	madeira	1	[{"added": {}}]	23	1
172	2025-07-14 17:27:13.379932-03	23	madeira	3		23	1
173	2025-07-14 17:46:12.88772-03	14	14 (Esco)	2	[{"added": {"name": "Carga", "object": "#20 - 0 un"}}]	21	1
174	2025-07-14 17:46:22.722422-03	14	14 (Esco)	2	[{"changed": {"name": "Carga", "object": "#20 - 39 kg", "fields": ["Quantidade"]}}]	21	1
175	2025-07-14 17:53:28.412773-03	14	14 (Esco)	2	[{"deleted": {"name": "Carga", "object": "#None - 390 kg"}}]	21	1
176	2025-07-14 17:54:06.564674-03	14	14 (Esco)	2	[{"added": {"name": "Carga", "object": "#21 - 0 kg"}}]	21	1
177	2025-07-14 18:06:55.154786-03	108	(#108) - (2025-07-14) - (Armac) - (Perigosos) (1090)	1	[{"added": {}}]	22	1
178	2025-07-15 09:06:33.248376-03	109	(#109)-(2025-07-15)-(Armac)-(Misto)-(330)	1	[{"added": {}}]	22	1
179	2025-07-15 09:10:50.189997-03	30	2025-07-15 - MWI4I17 - 4880 Kg	1	[{"added": {}}]	24	1
180	2025-07-15 09:11:53.019187-03	31	2025-07-14 - RWW7D96 - 12300 Kg	1	[{"added": {}}]	24	1
181	2025-07-15 09:12:17.662842-03	32	2025-07-14 - RWW7D96 - 12330 Kg	1	[{"added": {}}]	24	1
183	2025-07-15 09:55:29.198889-03	14	14 (Esco)	2	[{"deleted": {"name": "Carga", "object": "#None - 390 kg"}}]	21	1
184	2025-07-15 09:55:32.237192-03	14	14 (Esco)	3		21	1
185	2025-07-15 10:28:06.458892-03	1	1 (Frigol)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#1 - 0 kg"}}, {"added": {"name": "Carga", "object": "#2 - 0 kg"}}]	21	1
186	2025-07-15 10:31:07.067019-03	2	2 (Sotreq - Parauapebas)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#3 - 0 kg"}}]	21	1
187	2025-07-15 10:32:49.108702-03	3	3 (KGR - Pátio 2)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#4 - 0 kg"}}]	21	1
188	2025-07-15 11:27:51.736987-03	37	Ômega Service	1	[{"added": {}}]	19	1
189	2025-07-15 11:29:10.415806-03	110	(#110)-(2025-07-15)-(Ômega Service)-(RCC)-(9530)	1	[{"added": {}}]	22	1
190	2025-07-15 11:29:30.510554-03	33	2025-07-15 - RWW7D96 - 13240 Kg	1	[{"added": {}}]	24	1
191	2025-07-15 14:22:28.98918-03	111	(#111)-(2025-07-15)-(Ômega Service)-(RCC)-(15960)	1	[{"added": {}}]	22	1
192	2025-07-15 14:29:17.994105-03	111	(#111)-(2025-07-15)-(Ômega Service)-(RCC)-(3590)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
193	2025-07-15 14:37:25.782122-03	4	4 (Civil Master)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#5 - 0 kg"}}]	21	1
194	2025-07-15 14:41:05.74484-03	5	5 (OZ - Antas Norte)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#6 - 0 kg"}}, {"added": {"name": "Carga", "object": "#7 - 0 kg"}}]	21	1
195	2025-07-15 14:46:27.612778-03	34	2025-07-15 - RWW7D96 - 12370 Kg	1	[{"added": {}}]	24	1
196	2025-07-15 14:49:04.970761-03	100	100 - (2025-07-11)-(Sotreq - Parauapebas)-(Madeira)-(2500)	2	[{"changed": {"fields": ["Os"]}}]	22	1
197	2025-07-15 15:22:01.021063-03	38	Condomínio Nova Vida	1	[{"added": {}}]	19	1
198	2025-07-15 15:26:40.032572-03	112	112 - (2025-07-15)-(Condomínio Nova Vida)-(Misto)-(630)	1	[{"added": {}}]	22	1
199	2025-07-15 15:30:22.538519-03	113	113 - (2025-07-15)-(Intertek)-(Misto)-(3100)	1	[{"added": {}}]	22	1
200	2025-07-15 15:40:02.634291-03	35	2025-07-15 - NSZ4472 - 9360 Kg	1	[{"added": {}}]	24	1
201	2025-07-15 15:46:37.404743-03	113	113 - (2025-07-15)-(Intertek)-(Misto)-(3100)	2	[{"changed": {"fields": ["Motorista"]}}]	22	1
202	2025-07-15 15:47:18.470941-03	111	111 - (2025-07-15)-(Ômega Service)-(RCC)-(3590)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
203	2025-07-15 15:53:42.308857-03	111	111 - (2025-07-15)-(Ômega Service)-(RCC)-(3590)	2	[{"changed": {"fields": ["Os"]}}]	22	1
204	2025-07-15 15:53:59.789106-03	110	110 - (2025-07-15)-(Ômega Service)-(RCC)-(9530)	2	[{"changed": {"fields": ["Os"]}}]	22	1
1843	2026-02-25 16:25:59.992859-03	50	QJB0C64	1	[{"added": {}}]	26	1
205	2025-07-15 16:15:00.561742-03	6	6 (Epiroc)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#8 - 0 kg"}}]	21	1
206	2025-07-15 16:16:42.638135-03	7	7 (Plangecon)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#9 - 0 kg"}}, {"added": {"name": "Carga", "object": "#10 - 0 kg"}}]	21	1
207	2025-07-15 16:18:22.384832-03	8	8 (Posto Alex)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#11 - 0 kg"}}]	21	1
208	2025-07-15 16:26:43.837896-03	9	9 (Rip - Escritório)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#12 - 0 kg"}}]	21	1
209	2025-07-15 16:30:29.776252-03	10	10 (Aena)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#13 - 0 kg"}}]	21	1
210	2025-07-15 16:32:06.514739-03	11	11 (Traterra)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#14 - 0 kg"}}, {"added": {"name": "Carga", "object": "#15 - 0 kg"}}]	21	1
211	2025-07-15 16:33:40.270665-03	12	12 (Sotreq - Parauapebas)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#16 - 0 kg"}}]	21	1
212	2025-07-15 16:36:57.631261-03	13	13 (Partage Shopping)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#17 - 0 kg"}}]	21	1
213	2025-07-15 16:38:24.963121-03	14	14 (Esco)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#18 - 0 kg"}}]	21	1
214	2025-07-15 16:40:31.280657-03	15	15 (Sotreq - Canaã)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#19 - 0 kg"}}, {"added": {"name": "Carga", "object": "#20 - 0 kg"}}, {"added": {"name": "Carga", "object": "#21 - 0 kg"}}, {"added": {"name": "Carga", "object": "#22 - 0 kg"}}]	21	1
215	2025-07-15 16:41:15.474941-03	16	16 (Armac)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#23 - 0 kg"}}]	21	1
216	2025-07-15 16:41:54.707398-03	17	17 (OZ - Antas Norte)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#24 - 0 kg"}}]	21	1
217	2025-07-15 17:10:52.158359-03	114	114 - (2025-07-15)-(Geominas)-(Misto)-(130)	1	[{"added": {}}]	22	1
218	2025-07-15 17:20:06.244962-03	115	115 - (2025-07-15)-(KGR - Pátio 2)-(Misto)-(1090)	1	[{"added": {}}]	22	1
219	2025-07-16 10:40:19.959071-03	18	18 (Sotreq - Canaã)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#25 - 0 kg"}}, {"added": {"name": "Carga", "object": "#26 - 0 kg"}}, {"added": {"name": "Carga", "object": "#27 - 0 kg"}}]	21	1
220	2025-07-16 10:41:04.290531-03	19	19 (Giya)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#28 - 0 kg"}}]	21	1
221	2025-07-16 10:43:55.427356-03	20	20 (Civil Master)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#29 - 0 kg"}}]	21	1
222	2025-07-16 10:44:44.69704-03	21	21 (Sotreq - Parauapebas)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#30 - 0 kg"}}]	21	1
223	2025-07-16 10:45:35.539191-03	22	22 (Vale - Salobo)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#31 - 0 kg"}}]	21	1
224	2025-07-16 10:46:07.15413-03	23	23 (State Grid)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#32 - 0 kg"}}]	21	1
225	2025-07-16 10:46:24.51516-03	21	21 (Sotreq - Parauapebas)	2	[{"changed": {"name": "Carga", "object": "#30 - 2650 kg", "fields": ["Destino"]}}]	21	1
226	2025-07-16 10:46:37.428212-03	22	22 (Vale - Salobo)	2	[{"changed": {"name": "Carga", "object": "#31 - 1280 kg", "fields": ["Destino"]}}]	21	1
227	2025-07-16 10:48:52.873883-03	24	24 (FLSmidth)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#33 - 0 kg"}}]	21	1
228	2025-07-16 10:49:33.282461-03	25	25 (Sandvik)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#34 - 0 kg"}}]	21	1
229	2025-07-16 10:50:37.432981-03	26	26 (Epiroc)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#35 - 0 kg"}}]	21	1
230	2025-07-16 10:51:06.133221-03	27	27 (Canopus Veículos)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#36 - 0 kg"}}]	21	1
231	2025-07-16 10:52:11.954557-03	28	28 (Geosol)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#37 - 0 kg"}}]	21	1
232	2025-07-16 10:52:46.59114-03	29	29 (Esco)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#38 - 0 kg"}}]	21	1
233	2025-07-16 10:53:22.899485-03	30	30 (Vale - Salobo)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#39 - 0 kg"}}]	21	1
234	2025-07-16 10:55:08.924372-03	31	31 (FLSmidth)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#40 - 0 kg"}}]	21	1
235	2025-07-16 10:59:41.822718-03	116	116 - (2025-07-16)-(Geosol)-(Misto de CSAO)-(1030)	1	[{"added": {}}]	22	1
236	2025-07-16 11:01:18.539614-03	32	32 (Sotreq - Parauapebas)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#41 - 0 kg"}}]	21	1
237	2025-07-16 11:03:59.235273-03	33	33 (Esco)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#42 - 0 kg"}}]	21	1
238	2025-07-16 11:07:16.119558-03	34	34 (OZ - Antas Norte)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#43 - 0 kg"}}, {"added": {"name": "Carga", "object": "#44 - 0 kg"}}]	21	1
239	2025-07-16 11:08:32.975176-03	35	35 (Sotreq - Parauapebas)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#45 - 0 kg"}}]	21	1
240	2025-07-16 11:09:11.951915-03	36	36 (Esco)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#46 - 0 kg"}}]	21	1
241	2025-07-16 11:09:43.348862-03	37	37 (Plangecon)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#47 - 0 kg"}}]	21	1
242	2025-07-16 11:10:23.547252-03	38	38 (Armac)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#48 - 0 kg"}}]	21	1
243	2025-07-16 11:11:00.958827-03	38	38 (Armac)	2	[{"added": {"name": "Carga", "object": "#49 - 0 kg"}}]	21	1
244	2025-07-16 11:11:40.462473-03	39	39 (Ômega Service)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#50 - 0 kg"}}]	21	1
245	2025-07-16 11:12:03.580046-03	39	39 (Ômega Service)	2	[{"added": {"name": "Carga", "object": "#51 - 0 kg"}}]	21	1
246	2025-07-16 11:13:53.845951-03	40	40 (Condomínio Nova Vida)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#52 - 0 kg"}}]	21	1
247	2025-07-16 11:16:49.042141-03	41	41 (Intertek)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#53 - 0 kg"}}]	21	1
248	2025-07-16 11:17:26.841426-03	42	42 (Geominas)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#54 - 0 kg"}}]	21	1
249	2025-07-16 11:18:10.708816-03	43	43 (KGR - Pátio 2)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#55 - 0 kg"}}]	21	1
250	2025-07-16 11:19:14.809092-03	44	44 (Geosol)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#56 - 0 kg"}}]	21	1
251	2025-07-16 15:57:05.765504-03	117	117 - (2025-07-16)-(Litucera)-(Misto)-(12430)	1	[{"added": {}}]	22	1
252	2025-07-16 15:58:16.217237-03	117	117 - (2025-07-16)-(Litucera)-(Misto)-(12430)	2	[{"changed": {"fields": ["Entrada"]}}]	22	1
253	2025-07-16 16:00:51.384928-03	36	2025-07-16 - RWZ9B70 - 13640 Kg	1	[{"added": {}}]	24	1
254	2025-07-16 16:15:09.512842-03	115	115 - (2025-07-15)-(KGR - Pátio 2)-(Misto)-(1090)	2	[{"changed": {"fields": ["Os"]}}]	22	1
255	2025-07-16 16:19:15.733092-03	114	114 - (2025-07-15)-(Geominas)-(Misto)-(130)	2	[{"changed": {"fields": ["Os"]}}]	22	1
256	2025-07-17 09:36:01.762765-03	6	6 (Epiroc)	2	[{"changed": {"name": "Carga", "object": "#8 - 430 kg", "fields": ["Destino"]}}]	21	1
257	2025-07-17 15:51:00.141961-03	118	118 - (2025-07-17)-(Sotreq - Parauapebas)-(Madeira)-(1890)	1	[{"added": {}}]	22	1
258	2025-07-17 15:51:34.459118-03	45	45 (Sotreq - Parauapebas)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#57 - 0 kg"}}]	21	1
259	2025-07-17 15:51:45.20414-03	45	45 (Sotreq - Parauapebas)	2	[{"changed": {"name": "Carga", "object": "#57 - 0 kg", "fields": ["Quantidade"]}}]	21	1
260	2025-07-17 16:53:46.498723-03	119	119 - (2025-07-17)-(Geosol)-(Misto de CSAO)-(840)	1	[{"added": {}}]	22	1
261	2025-07-17 16:54:50.716674-03	46	46 (Geosol)	1	[{"added": {}}, {"added": {"name": "Carga", "object": "#58 - 0 kg"}}]	21	1
262	2025-07-17 17:02:44.543385-03	37	2025-07-17 - JBH0E45 - 13240 Kg	1	[{"added": {}}]	24	1
263	2025-07-18 16:19:16.896811-03	120	120 - (2025-07-18)-(Giya)-(RCC)-(11490)	1	[{"added": {}}]	22	1
264	2025-07-18 16:19:23.945739-03	120	120 - (2025-07-18)-(Giya)-(RCC)-(11490)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
265	2025-07-18 16:26:10.033566-03	121	121 - (2025-07-18)-(Ômega Service)-(Perigosos)-(970)	1	[{"added": {}}]	22	1
266	2025-07-18 18:00:02.755176-03	122	122 - (2025-07-18)-(Aena)-(Misto)-(7290)	1	[{"added": {}}]	22	1
267	2025-07-22 08:26:54.41621-03	122	122 - (2025-07-18)-(Aena)-(Misto)-(7290)	2	[{"changed": {"fields": ["Mtr"]}}]	22	1
268	2025-07-22 08:27:24.254582-03	122	122 - (2025-07-18)-(Aena)-(Misto)-(520)	2	[{"changed": {"fields": ["Tara", "Mtr"]}}]	22	1
269	2025-07-22 10:53:13.549894-03	123	123 - (2025-07-22)-(Condomínio Nova Vida)-(Misto)-(760)	1	[{"added": {}}]	22	1
270	2025-07-22 16:10:17.526211-03	124	124 - (2025-07-22)-(Partage Shopping)-(Papelão)-(2830)	1	[{"added": {}}]	22	1
271	2025-07-22 16:20:31.730384-03	125	125 - (2025-07-22)-(Geosol)-(Misto)-(860)	1	[{"added": {}}]	22	1
272	2025-07-22 16:38:51.317702-03	118	118 - (2025-07-17)-(Sotreq - Parauapebas)-(Madeira)-(1890)	2	[{"changed": {"fields": ["Os"]}}]	22	1
273	2025-07-22 18:04:00.391967-03	39	Hidral Press	1	[{"added": {}}]	19	1
274	2025-07-22 18:07:20.265814-03	126	126 - (2025-07-22)-(Hidral Press)-(Misto de CSAO)-(620)	1	[{"added": {}}]	22	1
275	2025-07-23 11:03:26.118654-03	127	127 - (2025-07-23)-(Geosol)-(Perigosos)-(5520)	1	[{"added": {}}]	22	1
276	2025-07-23 11:19:03.993245-03	127	127 - (2025-07-23)-(Geosol)-(Perigosos)-(440)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
277	2025-07-23 11:43:47.542852-03	124	124 - (2025-07-22)-(Partage Shopping)-(Papelão)-(2830)	2	[{"changed": {"fields": ["Os"]}}]	22	1
278	2025-07-23 17:10:45.199165-03	128	128 - (2025-07-21)-(Rip - Galpão)-(Misto)-(290)	1	[{"added": {}}]	22	1
279	2025-07-23 17:13:51.106615-03	129	129 - (2025-07-21)-(C.A.W.)-(RCC)-(1280)	1	[{"added": {}}]	22	1
280	2025-07-23 17:16:32.08454-03	130	130 - (2025-07-23)-(OZ - Antas Norte)-(Misto)-(13700)	1	[{"added": {}}]	22	1
281	2025-07-23 17:17:22.902459-03	130	130 - (2025-07-23)-(OZ - Antas Norte)-(Misto)-(13700)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
282	2025-07-23 17:17:52.156538-03	130	130 - (2025-07-23)-(OZ - Antas Norte)-(Misto)-(13700)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
283	2025-07-23 17:36:19.634538-03	130	130 - (2025-07-23)-(OZ - Antas Norte)-(Misto)-(660)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
284	2025-07-23 18:12:16.014517-03	38	2025-07-23 - RWW7D96 - 13040 Kg	1	[{"added": {}}]	24	1
285	2025-07-24 08:28:41.488158-03	131	131 - (2025-07-24)-(Sotreq - Canaã)-(Papelão)-(10370)	1	[{"added": {}}]	22	1
286	2025-07-24 08:37:55.582062-03	131	131 - (2025-07-24)-(Sotreq - Canaã)-(Papelão)-(550)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
287	2025-07-24 08:47:55.844813-03	132	132 - (2025-07-24)-(Sotreq - Canaã)-(Borracha Industrial)-(480)	1	[{"added": {}}]	22	1
288	2025-07-24 08:48:07.405463-03	132	132 - (2025-07-24)-(Sotreq - Canaã)-(Borracha Industrial)-(480)	2	[{"changed": {"fields": ["Placa"]}}]	22	1
289	2025-07-24 09:00:19.296312-03	133	133 - (2025-07-24)-(Sotreq - Canaã)-(Plástico)-(40)	1	[{"added": {}}]	22	1
290	2025-07-24 09:20:47.736642-03	134	134 - (2025-07-24)-(Sotreq - Canaã)-(Misto)-(9220)	1	[{"added": {}}]	22	1
291	2025-07-24 09:26:50.977838-03	134	134 - (2025-07-24)-(Sotreq - Canaã)-(Misto)-(130)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
292	2025-07-24 09:34:09.391397-03	40	Posto Boa Ventura	1	[{"added": {}}]	19	1
293	2025-07-24 09:38:18.120718-03	135	135 - (2025-07-24)-(Posto Boa Ventura)-(Misto de CSAO)-(460)	1	[{"added": {}}]	22	1
294	2025-07-24 09:41:02.887621-03	41	Auto Posto Vale Verde Filial	1	[{"added": {}}]	19	1
295	2025-07-24 09:44:07.284918-03	136	136 - (2025-07-24)-(Auto Posto Vale Verde Filial)-(Misto de CSAO)-(8630)	1	[{"added": {}}]	22	1
296	2025-07-24 09:49:38.999729-03	136	136 - (2025-07-24)-(Auto Posto Vale Verde Filial)-(Misto de CSAO)-(1760)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
297	2025-07-24 09:54:42.238909-03	42	ISL Centro Canaã	1	[{"added": {}}]	19	1
298	2025-07-24 09:56:57.135266-03	137	137 - (2025-07-24)-(ISL Centro Canaã)-(Misto de CSAO)-(260)	1	[{"added": {}}]	22	1
299	2025-07-24 11:22:29.767884-03	138	138 - (2025-07-24)-(C.A.W.)-(RCC)-(2170)	1	[{"added": {}}]	22	1
300	2025-07-24 15:07:06.784522-03	139	139 - (2025-07-24)-(CKTR)-(Misto)-(650)	1	[{"added": {}}]	22	1
301	2025-07-24 15:18:00.550978-03	15	Marcos J. M. Costa	1	[{"added": {}}]	20	1
302	2025-07-24 15:22:27.893678-03	7	Caminhão	1	[{"added": {}}]	27	1
303	2025-07-24 15:22:32.519405-03	14	JBW1D50	1	[{"added": {}}]	26	1
304	2025-07-24 15:25:36.944553-03	140	140 - (2025-07-24)-(Leopel)-(Fardo de Papelão)-(26500)	1	[{"added": {}}]	22	1
305	2025-07-24 18:39:45.552987-03	140	140 - (2025-07-24)-(Leopel)-(Fardo de Papelão)-(-11840)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
306	2025-07-24 18:39:59.908967-03	140	140 - (2025-07-24)-(Leopel)-(Fardo de Papelão)-(11840)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
307	2025-07-25 11:12:17.163625-03	141	141 - (2025-07-25)-(FLSmidth)-(Misto)-(1270)	1	[{"added": {}}]	22	1
308	2025-07-25 11:54:08.710966-03	142	142 - (2025-07-25)-(FLSmidth)-(Misto)-(300)	1	[{"added": {}}]	22	1
309	2025-07-25 15:03:46.811475-03	143	143 - (2025-07-25)-(Litucera)-(Misto)-(15220)	1	[{"added": {}}]	22	1
310	2025-07-25 15:07:10.63127-03	143	143 - (2025-07-25)-(Litucera)-(Misto)-(15220)	2	[{"changed": {"fields": ["Entrada"]}}]	22	1
311	2025-07-25 15:16:07.521742-03	144	144 - (2025-07-25)-(Sandvik)-(Papelão)-(270)	1	[{"added": {}}]	22	1
312	2025-07-25 15:26:51.955696-03	145	145 - (2025-07-25)-(Sandvik)-(Madeira)-(10440)	1	[{"added": {}}]	22	1
313	2025-07-25 15:32:27.873862-03	145	145 - (2025-07-25)-(Sandvik)-(Madeira)-(330)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
314	2025-07-25 16:29:46.541982-03	142	142 - (2025-07-25)-(FLSmidth)-(Misto)-(300)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
315	2025-07-28 08:44:34.243912-03	146	146 - (2025-07-28)-(VIX Ambiental)-(Perigosos)-(17090)	1	[{"added": {}}]	22	1
316	2025-07-28 08:49:24.868569-03	146	146 - (2025-07-28)-(VIX Ambiental)-(Perigosos)-(17090)	2	[{"changed": {"fields": ["Os"]}}]	22	1
317	2025-07-28 09:14:11.846714-03	147	147 - (2025-07-28)-(OZ - Pedra Branca)-(Perigosos)-(4570)	1	[{"added": {}}]	22	1
318	2025-07-28 11:00:55.073305-03	2	Willian	1	[{"added": {}}]	4	1
319	2025-07-28 11:02:37.348392-03	2	Willian	2	[{"changed": {"fields": ["User permissions"]}}]	4	1
320	2025-07-28 11:03:45.303172-03	2	Willian	2	[{"changed": {"fields": ["Staff status"]}}]	4	1
321	2025-07-28 11:05:44.222573-03	2	Willian	3		4	1
322	2025-07-28 11:22:13.104282-03	148	148 - (2025-07-28)-(Canopus Veículos)-(Misto)-(12550)	1	[{"added": {}}]	22	1
323	2025-07-28 11:35:30.86078-03	148	148 - (2025-07-28)-(Canopus Veículos)-(Misto)-(180)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
324	2025-07-28 17:02:23.433807-03	149	149 - (2025-07-28)-(Esco)-(RCC)-(2070)	1	[{"added": {}}]	22	1
325	2025-07-29 08:20:19.20109-03	16	Aparecido D. Xavier	1	[{"added": {}}]	20	1
326	2025-07-29 08:21:24.173801-03	15	AVP9150	1	[{"added": {}}]	26	1
327	2025-07-29 08:23:38.378504-03	151	151 - (2025-07-29)-(IPC)-(None)-(None)	1	[{"added": {}}]	22	1
328	2025-07-29 10:39:40.732371-03	24	Fardo de Plástico (Big Bag)	1	[{"added": {}}]	23	1
329	2025-07-29 10:39:48.18874-03	151	151 - (2025-07-29)-(IPC)-(Fardo de Plástico (Big Bag))-(11920)	2	[{"changed": {"fields": ["Res\\u00edduo", "Pb"]}}]	22	1
330	2025-07-29 10:40:51.20833-03	151	151 - (2025-07-29)-(IPC)-(None)-(11920)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
331	2025-07-29 10:40:59.452899-03	24	Fardo de Plástico(Big Bag)	2	[{"changed": {"fields": ["Nome"]}}]	23	1
332	2025-07-29 10:41:51.417112-03	151	151 - (2025-07-29)-(IPC)-(Fardo de Plástico(Big Bag))-(11920)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
333	2025-07-29 10:52:44.18224-03	3	3 - (2025-06-12)-(IPC)-(None)-(2260)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
334	2025-07-29 10:53:00.750138-03	3	Fardo de Plástico(PEAD)	2	[{"changed": {"fields": ["Nome"]}}]	23	1
335	2025-07-29 10:53:05.125027-03	3	3 - (2025-06-12)-(IPC)-(Fardo de Plástico(PEAD))-(2260)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
336	2025-07-29 10:53:22.250235-03	2	2 - (2025-06-12)-(IPC)-(None)-(650)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
337	2025-07-29 10:53:32.651268-03	5	Fardo de Plástico(Rígido)	2	[{"changed": {"fields": ["Nome"]}}]	23	1
338	2025-07-29 10:53:34.270556-03	2	2 - (2025-06-12)-(IPC)-(Fardo de Plástico(Rígido))-(650)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
339	2025-07-29 10:53:58.147005-03	1	1 - (2025-06-12)-(IPC)-(None)-(3810)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
340	2025-07-29 10:54:10.824758-03	4	Fardo de Plástico(Pet)	2	[{"changed": {"fields": ["Nome"]}}]	23	1
341	2025-07-29 10:54:14.67571-03	1	1 - (2025-06-12)-(IPC)-(Fardo de Plástico(Pet))-(3810)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
342	2025-07-29 11:15:11.499049-03	152	152 - (2025-07-29)-(IPC)-(Fardo de Plástico(Rígido))-(1580)	1	[{"added": {}}]	22	1
343	2025-07-29 11:17:17.110469-03	151	151 - (2025-07-29)-(IPC)-(Fardo de Plástico(Big Bag))-(11920)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
344	2025-07-29 11:17:50.182445-03	151	151 - (2025-07-29)-(IPC)-(Fardo de Plástico(Big Bag))-(11920)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
345	2025-07-29 11:19:52.261356-03	152	152 - (2025-07-29)-(IPC)-(Fardo de Plástico(Rígido))-(1580)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
346	2025-07-29 11:31:09.131213-03	43	PA PME Gabinete do Comando Geral	1	[{"added": {}}]	19	1
347	2025-07-29 11:32:20.668477-03	153	153 - (2025-07-29)-(IPC)-(None)-(None)	1	[{"added": {}}]	22	1
348	2025-07-29 11:34:16.75551-03	25	Fardo de Plástico(PP)	1	[{"added": {}}]	23	1
349	2025-07-29 11:36:54.556103-03	154	154 - (2025-07-29)-(Condomínio Nova Vida)-(Misto)-(640)	1	[{"added": {}}]	22	1
350	2025-07-29 11:47:39.971217-03	155	155 - (2025-07-29)-(PA PME Gabinete do Comando Geral)-(Misto)-(740)	1	[{"added": {}}]	22	1
351	2025-07-29 14:10:54.450673-03	153	153 - (2025-07-29)-(IPC)-(Fardo de Plástico(Pet))-(2890)	2	[{"changed": {"fields": ["Res\\u00edduo", "Pb"]}}]	22	1
352	2025-07-29 14:14:23.746104-03	153	153 - (2025-07-29)-(IPC)-(Fardo de Plástico(Pet))-(2890)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
353	2025-07-29 14:27:22.21777-03	151	151 - (2025-07-29)-(IPC)-(Fardo de Plástico(Big Bag))-(11920)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
354	2025-07-29 14:27:29.404209-03	152	152 - (2025-07-29)-(IPC)-(Fardo de Plástico(Rígido))-(1580)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
355	2025-07-29 14:27:53.58501-03	153	153 - (2025-07-29)-(IPC)-(Fardo de Plástico(Pet))-(2890)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
356	2025-07-29 14:29:01.14912-03	151	151 - (2025-07-29)-(IPC)-(Fardo de Plástico(Big Bag))-(11920)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
357	2025-07-29 14:29:12.617389-03	152	152 - (2025-07-29)-(IPC)-(Fardo de Plástico(Rígido))-(1580)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
358	2025-07-29 14:29:18.877984-03	153	153 - (2025-07-29)-(IPC)-(Fardo de Plástico(Pet))-(2890)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
359	2025-07-29 15:40:59.57842-03	156	156 - (2025-07-29)-(Armac)-(Madeira)-(10070)	1	[{"added": {}}]	22	1
360	2025-07-29 15:50:40.762662-03	156	156 - (2025-07-29)-(Armac)-(Madeira)-(520)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
361	2025-07-29 16:36:38.759685-03	157	157 - (2025-07-29)-(Sotreq - Parauapebas)-(Madeira)-(15370)	1	[{"added": {}}]	22	1
362	2025-07-29 16:56:56.936709-03	39	2025-07-29 - NSZ4472 - 9710 Kg	1	[{"added": {}}]	24	1
363	2025-07-29 16:57:23.461108-03	40	2025-07-29 - NSZ4472 - 9550 Kg	1	[{"added": {}}]	24	1
364	2025-07-29 17:07:52.697943-03	157	157 - (2025-07-29)-(Sotreq - Parauapebas)-(Madeira)-(2370)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
365	2025-07-29 17:08:09.752986-03	157	157 - (2025-07-29)-(Sotreq - Parauapebas)-(Madeira)-(2370)	2	[{"changed": {"fields": ["Os"]}}]	22	1
366	2025-07-29 17:12:30.65846-03	158	158 - (2025-07-29)-(Civil Master)-(Misto)-(50)	1	[{"added": {}}]	22	1
367	2025-07-29 17:12:44.042015-03	158	158 - (2025-07-29)-(Civil Master)-(Misto)-(40)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
368	2025-07-29 17:16:19.126879-03	159	159 - (2025-07-29)-(Armac)-(Perigosos)-(5750)	1	[{"added": {}}]	22	1
369	2025-07-29 17:21:54.291064-03	159	159 - (2025-07-29)-(Armac)-(Perigosos)-(480)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
370	2025-07-29 17:24:12.754094-03	160	160 - (2025-07-29)-(Armac)-(Misto)-(5270)	1	[{"added": {}}]	22	1
371	2025-07-29 17:24:25.733819-03	160	160 - (2025-07-29)-(Armac)-(Misto)-(5270)	2	[{"changed": {"fields": ["Os"]}}]	22	1
372	2025-07-29 17:38:13.960834-03	160	160 - (2025-07-29)-(Armac)-(Misto)-(170)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
373	2025-07-29 17:43:22.817631-03	161	161 - (2025-07-29)-(OZ - Antas Norte)-(Misto de CSAO)-(9050)	1	[{"added": {}}]	22	1
374	2025-07-29 17:54:09.241728-03	161	161 - (2025-07-29)-(OZ - Antas Norte)-(Misto de CSAO)-(9050)	2	[]	22	1
375	2025-07-30 09:06:58.313834-03	161	161 - (2025-07-29)-(OZ - Antas Norte)-(Misto de CSAO)-(1530)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
376	2025-07-30 09:12:39.586162-03	162	162 - (2025-07-30)-(OZ - Antas Norte)-(Perigosos)-(7520)	1	[{"added": {}}]	22	1
377	2025-07-30 09:18:25.589726-03	162	162 - (2025-07-30)-(OZ - Antas Norte)-(Perigosos)-(680)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
378	2025-07-30 11:38:26.166819-03	10	Perigoso	2	[{"changed": {"fields": ["Nome"]}}]	23	1
379	2025-07-30 11:38:33.738179-03	10	Perigosos	2	[{"changed": {"fields": ["Nome"]}}]	23	1
380	2025-07-30 11:49:03.183435-03	41	2025-07-29 - JBH0E45 - 13000 Kg	1	[{"added": {}}]	24	1
381	2025-07-30 14:34:37.165-03	163	163 - (2025-07-30)-(Geosol)-(Misto)-(14690)	1	[{"added": {}}]	22	1
382	2025-07-30 14:35:33.560326-03	163	163 - (2025-07-30)-(Geosol)-(Misto)-(1290)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
383	2025-07-30 14:43:02.81556-03	163	163 - (2025-07-30)-(Geosol)-(Misto)-(1630)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
384	2025-07-30 14:56:44.106884-03	164	164 - (2025-07-30)-(Rip - Escritório)-(Misto)-(10060)	1	[{"added": {}}]	22	1
385	2025-07-30 15:00:38.54442-03	17	André G. Silverio	1	[{"added": {}}]	20	1
386	2025-07-30 15:01:22.476689-03	16	ESU9B91	1	[{"added": {}}]	26	1
387	2025-07-30 15:03:43.495648-03	26	Fardo de Plástico(Maleável)	1	[{"added": {}}]	23	1
388	2025-07-30 15:05:21.322117-03	165	165 - (2025-07-30)-(IPC)-(Fardo de Plástico(Maleável))-(10430)	1	[{"added": {}}]	22	1
389	2025-07-30 15:06:48.666118-03	164	164 - (2025-07-30)-(Rip - Escritório)-(Misto)-(220)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
390	2025-07-30 15:56:12.266161-03	27	Fardo de Plástico(PF)	1	[{"added": {}}]	23	1
391	2025-07-30 15:57:09.683165-03	166	166 - (2025-07-30)-(IPC)-(Fardo de Plástico(PF))-(2250)	1	[{"added": {}}]	22	1
392	2025-07-30 15:57:17.317603-03	166	166 - (2025-07-30)-(IPC)-(Fardo de Plástico(PF))-(2250)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
393	2025-07-30 15:57:23.989926-03	166	166 - (2025-07-30)-(IPC)-(Fardo de Plástico(PF))-(2250)	2	[]	22	1
394	2025-07-30 16:27:04.594898-03	167	167 - (2025-07-30)-(IPC)-(Fardo de Plástico(Big Bag))-(3440)	1	[{"added": {}}]	22	1
395	2025-07-30 16:32:57.767991-03	167	167 - (2025-07-30)-(IPC)-(Fardo de Plástico(Big Bag))-(3440)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
396	2025-07-30 16:48:15.859755-03	168	168 - (2025-07-30)-(IPC)-(None)-(None)	1	[{"added": {}}]	22	1
397	2025-07-30 17:19:08.646771-03	168	168 - (2025-07-30)-(IPC)-(Fardo de Plástico(PEAD))-(1020)	2	[{"changed": {"fields": ["Res\\u00edduo", "Pb", "Adi\\u00e7\\u00e3o"]}}]	22	1
398	2025-07-30 17:25:09.161935-03	27	Fardo de Plástico(PS)	2	[{"changed": {"fields": ["Nome", "Descri\\u00e7\\u00e3o"]}}]	23	1
399	2025-07-30 17:25:22.065185-03	166	166 - (2025-07-30)-(IPC)-(Fardo de Plástico(PS))-(2250)	2	[]	22	1
400	2025-07-30 19:15:12.083317-03	169	169 - (2025-07-30)-(IPC)-(Fardo de Plástico(Pet))-(1760)	1	[{"added": {}}]	22	1
401	2025-07-31 08:19:00.608592-03	170	170 - (2025-07-31)-(OZ - Antas Norte)-(Perigosos)-(1990)	1	[{"added": {}}]	22	1
402	2025-07-31 08:50:45.111699-03	42	2025-07-31 - RWW7D96 - 12740 Kg	1	[{"added": {}}]	24	1
403	2025-07-31 11:10:26.427353-03	171	171 - (2025-07-31)-(Geosol)-(Perigosos)-(110)	1	[{"added": {}}]	22	1
404	2025-07-31 14:45:50.799507-03	44	CCNB	1	[{"added": {}}]	19	1
405	2025-07-31 14:46:47.83456-03	172	172 - (2025-07-31)-(CCNB)-(Misto)-(300)	1	[{"added": {}}]	22	1
406	2025-07-31 15:08:55.513484-03	173	173 - (2025-07-31)-(CCNB)-(Madeira)-(1020)	1	[{"added": {}}]	22	1
407	2025-07-31 15:43:21.757003-03	174	174 - (2025-07-31)-(Canopus Veículos)-(Misto)-(60)	1	[{"added": {}}]	22	1
408	2025-07-31 18:25:28.346637-03	175	175 - (2025-07-31)-(Traterra)-(Misto)-(610)	1	[{"added": {}}]	22	1
409	2025-07-31 18:30:36.665774-03	45	Link's Manutenções de Equipamentos	1	[{"added": {}}]	19	1
410	2025-07-31 18:32:25.79596-03	46	Auto Posto Açaí	1	[{"added": {}}]	19	1
411	2025-07-31 18:33:18.225554-03	176	176 - (2025-07-31)-(Auto Posto Açaí)-(Perigosos)-(290)	1	[{"added": {}}]	22	1
412	2025-07-31 18:34:21.749067-03	177	177 - (2025-07-31)-(Link's Manutenções de Equipamentos)-(Perigosos)-(270)	1	[{"added": {}}]	22	1
413	2025-07-31 18:35:04.565001-03	178	178 - (2025-07-31)-(FLSmidth)-(Perigosos)-(5790)	1	[{"added": {}}]	22	1
414	2025-07-31 18:35:09.247895-03	178	178 - (2025-07-31)-(FLSmidth)-(Perigosos)-(5790)	2	[{"changed": {"fields": ["Entrada"]}}]	22	1
415	2025-08-01 08:32:16.560242-03	178	178 - (2025-07-31)-(FLSmidth)-(Perigosos)-(690)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
416	2025-08-01 08:55:54.97078-03	44	CCBN	2	[{"changed": {"fields": ["Nome fantasia"]}}]	19	1
417	2025-08-01 11:39:16.024739-03	179	179 - (2025-08-01)-(Aena)-(Misto)-(530)	1	[{"added": {}}]	22	1
418	2025-08-01 11:42:04.939767-03	46	VS -10	2	[{"changed": {"fields": ["Nome fantasia"]}}]	19	1
419	2025-08-01 11:47:12.713518-03	46	VS-10	2	[{"changed": {"fields": ["Nome fantasia"]}}]	19	1
420	2025-08-04 11:09:39.405848-03	180	180 - (2025-08-04)-(Epiroc)-(Misto)-(1850)	1	[{"added": {}}]	22	1
421	2025-08-04 11:11:15.77441-03	181	181 - (2025-08-04)-(Geominas)-(Misto)-(1650)	1	[{"added": {}}]	22	1
422	2025-08-04 11:20:44.43524-03	182	182 - (2025-08-04)-(Sandvik)-(Perigosos)-(780)	1	[{"added": {}}]	22	1
423	2025-08-04 16:01:12.143727-03	183	183 - (2025-08-04)-(Epiroc)-(Papelão)-(220)	1	[{"added": {}}]	22	1
424	2025-08-04 16:02:40.328156-03	184	184 - (2025-08-04)-(Epiroc)-(Papelão)-(200)	1	[{"added": {}}]	22	1
425	2025-08-04 16:09:28.40573-03	47	Apaut	1	[{"added": {}}]	19	1
426	2025-08-04 16:09:34.853249-03	180	180 - (2025-08-04)-(Apaut)-(Misto)-(1850)	2	[{"changed": {"fields": ["Cliente"]}}]	22	1
427	2025-08-04 17:21:30.311447-03	185	185 - (2025-08-04)-(Geosol)-(Misto de CSAO)-(2130)	1	[{"added": {}}]	22	1
428	2025-08-04 17:26:12.352751-03	185	185 - (2025-08-04)-(Geosol)-(Misto de CSAO)-(2130)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
429	2025-08-06 08:12:30.488183-03	186	186 - (2025-08-05)-(Condomínio Nova Vida)-(Misto)-(510)	1	[{"added": {}}]	22	1
430	2025-08-06 08:14:24.319894-03	187	187 - (2025-08-05)-(CCBN)-(Madeira)-(800)	1	[{"added": {}}]	22	1
431	2025-08-06 08:15:11.517492-03	188	188 - (2025-08-05)-(CCBN)-(RCC)-(2480)	1	[{"added": {}}]	22	1
432	2025-08-06 16:40:23.831599-03	189	189 - (2025-08-06)-(OZ - Antas Norte)-(Misto)-(870)	1	[{"added": {}}]	22	1
433	2025-08-07 11:03:51.027259-03	28	Orgânico	1	[{"added": {}}]	23	1
434	2025-08-07 11:04:09.717585-03	190	190 - (2025-08-07)-(Partage Shopping)-(Orgânico)-(1530)	1	[{"added": {}}]	22	1
435	2025-08-07 14:53:14.045663-03	191	191 - (2025-08-07)-(Litucera)-(Misto)-(27420)	1	[{"added": {}}]	22	1
436	2025-08-07 14:56:18.54027-03	146	146 - (2025-07-28)-(VIX Ambiental)-(Perigosos)-(17090)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
437	2025-08-07 14:56:29.595452-03	91	91 - (2025-07-09)-(VIX Ambiental)-(Perigosos)-(11470)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
438	2025-08-07 15:02:20.491506-03	191	191 - (2025-08-07)-(Litucera)-(Misto)-(13970)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
439	2025-08-07 15:17:10.220228-03	192	192 - (2025-08-07)-(VIX Ambiental)-(None)-(14270)	1	[{"added": {}}]	22	1
440	2025-08-07 15:18:35.814185-03	192	192 - (2025-08-07)-(VIX Ambiental)-(Perigosos)-(14270)	2	[{"changed": {"fields": ["Res\\u00edduo", "Respons\\u00e1vel", "Adi\\u00e7\\u00e3o"]}}]	22	1
441	2025-08-07 15:56:38.05299-03	193	193 - (2025-08-07)-(VIX Ambiental)-(Perigosos)-(14330)	1	[{"added": {}}]	22	1
442	2025-08-07 16:38:19.745987-03	194	194 - (2025-08-07)-(Traterra)-(Perigosos)-(730)	1	[{"added": {}}]	22	1
443	2025-08-07 17:17:00.187612-03	195	195 - (2025-08-07)-(Vale - Salobo)-(Madeira)-(680)	1	[{"added": {}}]	22	1
444	2025-08-08 10:13:45.560684-03	196	196 - (2025-08-08)-(Canopus Veículos)-(Misto)-(340)	1	[{"added": {}}]	22	1
445	2025-08-11 09:42:11.659224-03	197	197 - (2025-08-08)-(Intertek)-(Perigosos)-(5130)	1	[{"added": {}}]	22	1
446	2025-08-11 09:44:49.769944-03	198	198 - (2025-08-11)-(Partage Shopping)-(Misto)-(1410)	1	[{"added": {}}]	22	1
447	2025-08-11 10:42:45.101503-03	17	PRZ3D34	1	[{"added": {}}]	26	1
448	2025-08-11 10:47:40.926012-03	199	199 - (2025-08-11)-(VIX Ambiental)-(Perigosos)-(14590)	1	[{"added": {}}]	22	1
449	2025-08-11 10:51:19.114699-03	199	199 - (2025-08-11)-(VIX Ambiental)-(Perigosos)-(14590)	2	[{"changed": {"fields": ["Motorista"]}}]	22	1
450	2025-08-11 11:04:01.013017-03	18	Evando M. Silva	1	[{"added": {}}]	20	1
451	2025-08-11 11:04:10.719812-03	199	199 - (2025-08-11)-(VIX Ambiental)-(Perigosos)-(14590)	2	[{"changed": {"fields": ["Motorista"]}}]	22	1
452	2025-08-11 11:34:50.34305-03	201	201 - (2025-08-11)-(Partage Shopping)-(Papelão)-(15090)	1	[{"added": {}}]	22	1
453	2025-08-11 16:14:20.98475-03	202	202 - (2025-08-11)-(Partage Shopping)-(Misto)-(1380)	1	[{"added": {}}]	22	1
454	2025-08-12 15:53:09.412323-03	201	201 - (2025-08-11)-(Partage Shopping)-(Papelão)-(3160)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
455	2025-08-12 16:00:38.793911-03	203	203 - (2025-08-12)-(Condomínio Nova Vida)-(Misto)-(13200)	1	[{"added": {}}]	22	1
456	2025-08-12 16:05:32.81273-03	203	203 - (2025-08-12)-(Condomínio Nova Vida)-(Misto)-(660)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
457	2025-08-12 16:06:38.568786-03	204	204 - (2025-08-12)-(Partage Shopping)-(Misto)-(13560)	1	[{"added": {}}]	22	1
458	2025-08-12 16:10:37.658889-03	204	204 - (2025-08-12)-(Partage Shopping)-(Misto)-(380)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
459	2025-08-12 16:10:54.630649-03	204	204 - (2025-08-12)-(Partage Shopping)-(Misto)-(13560)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
460	2025-08-12 16:19:40.45763-03	202	202 - (2025-08-11)-(Partage Shopping)-(Misto)-(1380)	2	[{"changed": {"fields": ["Motorista"]}}]	22	1
461	2025-08-12 16:56:44.237068-03	205	205 - (2025-08-12)-(KGR - Pátio 2)-(Misto)-(1840)	1	[{"added": {}}]	22	1
462	2025-08-12 17:04:39.112342-03	19	Mateus S. Araújo	1	[{"added": {}}]	20	1
463	2025-08-12 17:08:41.872944-03	206	206 - (2025-08-12)-(Frigol)-(Plástico)-(3190)	1	[{"added": {}}]	22	1
464	2025-08-13 10:25:52.492828-03	48	Friboi Frigorifico JBS	1	[{"added": {}}]	19	1
465	2025-08-13 10:27:47.672288-03	207	207 - (2025-08-13)-(Friboi Frigorifico JBS)-(Madeira)-(23660)	1	[{"added": {}}]	22	1
466	2025-08-13 10:31:51.177224-03	207	207 - (2025-08-13)-(Friboi Frigorifico JBS)-(Madeira)-(23660)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
467	2025-08-13 10:34:40.953181-03	204	204 - (2025-08-12)-(Partage Shopping)-(Misto)-(380)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
468	2025-08-13 11:44:02.957557-03	208	208 - (2025-08-13)-(Partage Shopping)-(Misto)-(850)	1	[{"added": {}}]	22	1
469	2025-08-13 11:44:58.577707-03	208	208 - (2025-08-13)-(Partage Shopping)-(Misto)-(850)	2	[{"changed": {"fields": ["Os"]}}]	22	1
470	2025-08-14 09:31:53.844899-03	49	Correias Mercúrio	1	[{"added": {}}]	19	1
471	2025-08-14 09:34:52.714987-03	29	Cavaco	1	[{"added": {}}]	23	1
472	2025-08-14 09:35:18.235467-03	209	209 - (2025-08-14)-(Correias Mercúrio)-(Cavaco)-(21760)	1	[{"added": {}}]	22	1
473	2025-08-14 09:51:04.480203-03	207	207 - (2025-08-13)-(Friboi Frigorifico JBS)-(Cavaco)-(23660)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
474	2025-08-14 09:51:34.873549-03	209	209 - (2025-08-14)-(Correias Mercúrio)-(Cavaco)-(21760)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
475	2025-08-14 10:26:54.429956-03	48	Friboi Frigorifico JBS	2	[{"changed": {"fields": ["Cnpj"]}}]	19	1
476	2025-08-14 10:27:39.172734-03	209	209 - (2025-08-14)-(Correias Mercúrio)-(Cavaco)-(21760)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
477	2025-08-14 10:29:20.065211-03	210	210 - (2025-08-14)-(Friboi Frigorifico JBS)-(Cavaco)-(24810)	1	[{"added": {}}]	22	1
478	2025-08-14 10:57:48.152512-03	211	211 - (2025-08-14)-(Partage Shopping)-(Misto)-(650)	1	[{"added": {}}]	22	1
479	2025-08-14 10:58:08.38081-03	211	211 - (2025-08-14)-(Partage Shopping)-(Misto)-(650)	2	[{"changed": {"fields": ["Os"]}}]	22	1
480	2025-08-14 15:39:00.841101-03	212	212 - (2025-08-14)-(Canopus Veículos)-(Misto)-(90)	1	[{"added": {}}]	22	1
481	2025-08-14 15:40:28.063781-03	213	213 - (2025-08-14)-(Aena)-(Misto)-(550)	1	[{"added": {}}]	22	1
482	2025-08-18 16:17:33.991707-03	214	214 - (2025-08-18)-(Partage Shopping)-(Orgânico)-(1670)	1	[{"added": {}}]	22	1
483	2025-08-18 16:18:13.005943-03	215	215 - (2025-08-18)-(Partage Shopping)-(Orgânico)-(470)	1	[{"added": {}}]	22	1
484	2025-08-18 16:21:52.033796-03	50	Cerâmica Carajás	1	[{"added": {}}]	19	1
485	2025-08-18 16:22:56.968176-03	216	216 - (2025-08-18)-(Cerâmica Carajás)-(Cavaco)-(21540)	1	[{"added": {}}]	22	1
486	2025-08-18 16:23:42.533485-03	217	217 - (2025-08-18)-(Geominas)-(Misto)-(100)	1	[{"added": {}}]	22	1
487	2025-08-18 16:25:20.461658-03	218	218 - (2025-08-18)-(FLSmidth)-(Misto)-(180)	1	[{"added": {}}]	22	1
488	2025-08-18 16:26:10.265465-03	219	219 - (2025-08-18)-(FLSmidth)-(Plástico)-(70)	1	[{"added": {}}]	22	1
489	2025-08-18 16:26:57.572612-03	220	220 - (2025-08-18)-(FLSmidth)-(Papelão)-(100)	1	[{"added": {}}]	22	1
490	2025-08-18 16:27:42.328663-03	221	221 - (2025-08-18)-(Plangecon)-(Perigosos)-(1290)	1	[{"added": {}}]	22	1
491	2025-08-18 17:08:49.976567-03	222	222 - (2025-08-18)-(Litucera)-(Misto)-(11170)	1	[{"added": {}}]	22	1
492	2025-08-19 08:57:29.109797-03	222	222 - (2025-08-18)-(Litucera)-(Misto)-(11170)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
493	2025-08-19 09:08:00.192359-03	223	223 - (2025-08-18)-(Esco)-(Madeira)-(960)	1	[{"added": {}}]	22	1
494	2025-08-19 09:10:46.836144-03	224	224 - (2025-08-18)-(FLSmidth)-(Perigosos)-(1090)	1	[{"added": {}}]	22	1
495	2025-08-19 10:03:25.861247-03	225	225 - (2025-08-19)-(Tasa Lubrificantes)-(Óleo)-(1640)	1	[{"added": {}}]	22	1
496	2025-08-19 15:39:05.625344-03	226	226 - (2025-08-19)-(Partage Shopping)-(Orgânico)-(1210)	1	[{"added": {}}]	22	1
497	2025-08-19 15:40:41.000032-03	227	227 - (2025-08-19)-(Armac)-(Perigosos)-(640)	1	[{"added": {}}]	22	1
498	2025-08-19 15:42:25.891752-03	20	Iranildo	1	[{"added": {}}]	20	1
499	2025-08-19 15:42:58.403364-03	228	228 - (2025-08-19)-(Friboi Frigorifico JBS)-(Cavaco)-(21230)	1	[{"added": {}}]	22	1
500	2025-08-19 15:44:51.743814-03	229	229 - (2025-08-19)-(Sotreq - Parauapebas)-(Madeira)-(2340)	1	[{"added": {}}]	22	1
501	2025-08-19 15:46:05.419571-03	230	230 - (2025-08-19)-(Armac)-(Misto)-(260)	1	[{"added": {}}]	22	1
502	2025-08-19 15:47:57.923093-03	231	231 - (2025-08-19)-(Cerâmica Carajás)-(Cavaco)-(22190)	1	[{"added": {}}]	22	1
503	2025-08-20 10:00:46.07941-03	232	232 - (2025-08-20)-(Partage Shopping)-(Orgânico)-(830)	1	[{"added": {}}]	22	1
504	2025-08-20 11:42:12.143315-03	233	233 - (2025-08-20)-(Friboi Frigorifico JBS)-(Cavaco)-(24560)	1	[{"added": {}}]	22	1
505	2025-08-20 11:42:17.769583-03	233	233 - (2025-08-20)-(Friboi Frigorifico JBS)-(Cavaco)-(24560)	2	[{"changed": {"fields": ["Entrada"]}}]	22	1
506	2025-08-20 14:19:08.965416-03	234	234 - (2025-08-20)-(Geosol)-(Misto)-(1420)	1	[{"added": {}}]	22	1
507	2025-08-20 17:01:09.087029-03	235	235 - (2025-08-20)-(Epiroc)-(Papelão)-(340)	1	[{"added": {}}]	22	1
508	2025-08-20 17:52:52.297307-03	236	236 - (2025-08-20)-(OZ - Antas Norte)-(Misto)-(13600)	1	[{"added": {}}]	22	1
509	2025-08-20 17:54:10.770322-03	237	237 - (2025-08-20)-(Ômega Service)-(Perigosos)-(8740)	1	[{"added": {}}]	22	1
510	2025-08-20 17:54:52.585799-03	238	238 - (2025-08-20)-(Epiroc)-(Madeira)-(10100)	1	[{"added": {}}]	22	1
511	2025-08-20 18:01:31.666407-03	236	236 - (2025-08-20)-(OZ - Antas Norte)-(Misto)-(560)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
512	2025-08-20 18:10:06.444379-03	237	237 - (2025-08-20)-(Ômega Service)-(Perigosos)-(1870)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
513	2025-08-20 18:14:54.752356-03	238	238 - (2025-08-20)-(Epiroc)-(Madeira)-(400)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
514	2025-08-20 18:16:14.149088-03	239	239 - (2025-08-20)-(Epiroc)-(Plástico)-(9700)	1	[{"added": {}}]	22	1
515	2025-08-21 08:42:52.669391-03	239	239 - (2025-08-20)-(Epiroc)-(Plástico)-(110)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
516	2025-08-21 15:41:50.277681-03	240	240 - (2025-08-21)-(C.A.W.)-(RCC)-(2270)	1	[{"added": {}}]	22	1
517	2025-08-21 15:42:53.878817-03	241	241 - (2025-08-21)-(C.A.W.)-(RCC)-(1510)	1	[{"added": {}}]	22	1
518	2025-08-21 18:23:42.199065-03	242	242 - (2025-08-21)-(CCBN)-(Misto)-(1220)	1	[{"added": {}}]	22	1
519	2025-08-22 08:42:59.86572-03	243	243 - (2025-08-21)-(Condomínio Nova Vida)-(Misto)-(660)	1	[{"added": {}}]	22	1
520	2025-08-22 08:51:10.831681-03	244	244 - (2025-08-21)-(Canopus Veículos)-(Papelão)-(210)	1	[{"added": {}}]	22	1
521	2025-08-22 08:52:08.821807-03	245	245 - (2025-08-21)-(Friboi Frigorifico JBS)-(Cavaco)-(25290)	1	[{"added": {}}]	22	1
522	2025-08-22 08:53:13.970421-03	246	246 - (2025-08-21)-(Geosol)-(Perigosos)-(930)	1	[{"added": {}}]	22	1
523	2025-08-22 08:54:19.218148-03	247	247 - (2025-08-21)-(Partage Shopping)-(Orgânico)-(840)	1	[{"added": {}}]	22	1
524	2025-08-22 08:56:09.480521-03	18	PEM4D23	1	[{"added": {}}]	26	1
525	2025-08-22 08:56:41.92456-03	248	248 - (2025-08-21)-(Sotreq - Parauapebas)-(Madeira)-(1770)	1	[{"added": {}}]	22	1
526	2025-08-22 09:06:46.801784-03	249	249 - (2025-08-22)-(Friboi Frigorifico JBS)-(Cavaco)-(24630)	1	[{"added": {}}]	22	1
527	2025-08-22 10:38:40.011198-03	250	250 - (2025-08-22)-(Geominas)-(Misto)-(70)	1	[{"added": {}}]	22	1
528	2025-08-25 10:35:17.480767-03	251	251 - (2025-08-25)-(Friboi Frigorifico JBS)-(Cavaco)-(None)	1	[{"added": {}}]	22	1
529	2025-08-25 11:02:29.569866-03	251	251 - (2025-08-25)-(Friboi Frigorifico JBS)-(Cavaco)-(24670)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
530	2025-08-25 11:40:31.299365-03	252	252 - (2025-08-25)-(KGR - Pátio 2)-(Misto)-(1260)	1	[{"added": {}}]	22	1
531	2025-08-25 11:42:17.563829-03	43	2025-08-25 - RWT4E53 - 22250 Kg	1	[{"added": {}}]	24	1
532	2025-08-25 11:43:42.906468-03	44	2025-08-13 - PRZ3D34 - 21350 Kg	1	[{"added": {}}]	24	1
533	2025-08-25 11:47:41.595965-03	253	253 - (2025-08-25)-(CCBN)-(Misto)-(5380)	1	[{"added": {}}]	22	1
534	2025-08-25 15:55:31.367972-03	253	253 - (2025-08-25)-(CCBN)-(Misto)-(430)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
535	2025-08-25 16:26:42.868623-03	254	254 - (2025-08-25)-(Litucera)-(Misto)-(9120)	1	[{"added": {}}]	22	1
536	2025-08-25 16:29:21.99074-03	254	254 - (2025-08-25)-(Litucera)-(Misto)-(9120)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
537	2025-08-25 16:32:14.391292-03	255	255 - (2025-08-25)-(Rip - Escritório)-(Misto)-(330)	1	[{"added": {}}]	22	1
538	2025-08-26 08:37:45.962124-03	256	256 - (2025-08-26)-(Sotreq - Canaã)-(Misto)-(270)	1	[{"added": {}}]	22	1
539	2025-08-26 08:37:57.204339-03	256	256 - (2025-08-25)-(Sotreq - Canaã)-(Misto)-(270)	2	[{"changed": {"fields": ["Data"]}}]	22	1
540	2025-08-26 08:38:02.79268-03	256	256 - (2025-08-26)-(Sotreq - Canaã)-(Misto)-(270)	2	[{"changed": {"fields": ["Data"]}}]	22	1
541	2025-08-26 08:51:06.465314-03	257	257 - (2025-08-26)-(Sotreq - Canaã)-(Madeira)-(1040)	1	[{"added": {}}]	22	1
542	2025-08-26 11:15:53.285782-03	258	258 - (2025-08-26)-(Cerâmica Carajás)-(Cavaco)-(None)	1	[{"added": {}}]	22	1
543	2025-08-26 16:19:28.126554-03	258	258 - (2025-08-26)-(Cerâmica Carajás)-(Cavaco)-(26360)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
544	2025-08-27 09:32:13.334809-03	45	2025-08-26 - JBH0E45 - 21060 Kg	1	[{"added": {}}]	24	1
545	2025-08-27 09:40:22.373875-03	259	259 - (2025-08-26)-(PA PME Gabinete do Comando Geral)-(Misto)-(310)	1	[{"added": {}}]	22	1
546	2025-08-27 09:55:13.041196-03	260	260 - (2025-08-27)-(Friboi Frigorifico JBS)-(Cavaco)-(25410)	1	[{"added": {}}]	22	1
547	2025-08-27 10:01:24.687215-03	261	261 - (2025-08-26)-(Condomínio Nova Vida)-(Misto)-(500)	1	[{"added": {}}]	22	1
548	2025-08-27 10:04:47.588737-03	262	262 - (2025-08-26)-(Traterra)-(Misto)-(510)	1	[{"added": {}}]	22	1
549	2025-08-27 10:07:16.977311-03	263	263 - (2025-08-26)-(Geominas)-(Madeira)-(560)	1	[{"added": {}}]	22	1
550	2025-08-27 10:11:11.879808-03	264	264 - (2025-08-26)-(Geominas)-(Misto)-(1310)	1	[{"added": {}}]	22	1
551	2025-08-28 09:09:58.041562-03	265	265 - (2025-08-27)-(Geosol)-(Perigosos)-(370)	1	[{"added": {}}]	22	1
552	2025-08-28 09:12:11.305162-03	266	266 - (2025-08-27)-(Geosol)-(Misto de CSAO)-(2950)	1	[{"added": {}}]	22	1
553	2025-08-28 09:15:27.93117-03	267	267 - (2025-08-27)-(Civil Master)-(Misto)-(120)	1	[{"added": {}}]	22	1
554	2025-08-28 09:16:44.773925-03	268	268 - (2025-08-27)-(Civil Master)-(Borracha Industrial)-(1430)	1	[{"added": {}}]	22	1
555	2025-08-28 09:17:11.557007-03	268	268 - (2025-08-27)-(Civil Master)-(Borracha Industrial)-(1430)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
556	2025-08-28 09:29:08.552078-03	269	269 - (2025-08-28)-(Friboi Frigorifico JBS)-(Cavaco)-(24620)	1	[{"added": {}}]	22	1
557	2025-08-28 09:38:26.158874-03	51	Alterosa Pneus	1	[{"added": {}}]	19	1
558	2025-08-28 09:38:58.395325-03	270	270 - (2025-08-27)-(Alterosa Pneus)-(Cavaco)-(19230)	1	[{"added": {}}]	22	1
559	2025-08-28 09:42:00.6385-03	20	Iranilson C. Aroucha	2	[{"changed": {"fields": ["Nome", "Abrevia\\u00e7\\u00e3o"]}}]	20	1
560	2025-08-28 09:45:14.116305-03	271	271 - (2025-08-27)-(VIX Ambiental)-(Perigosos)-(12890)	1	[{"added": {}}]	22	1
561	2025-08-28 09:47:32.317723-03	272	272 - (2025-08-28)-(OZ - Pedra Branca)-(Misto de CSAO)-(2440)	1	[{"added": {}}]	22	1
562	2025-08-28 09:58:53.17129-03	273	273 - (2025-08-28)-(Canopus Veículos)-(Misto)-(160)	1	[{"added": {}}]	22	1
563	2025-08-28 18:16:01.165711-03	274	274 - (2025-08-28)-(Partage Shopping)-(Papelão)-(2860)	1	[{"added": {}}]	22	1
564	2025-08-28 18:18:49.639781-03	275	275 - (2025-08-28)-(CCBN)-(Sucata Metálica Ferrosa)-(720)	1	[{"added": {}}]	22	1
565	2025-08-28 18:19:52.192341-03	276	276 - (2025-08-28)-(CCBN)-(Misto)-(50)	1	[{"added": {}}]	22	1
566	2025-08-29 10:57:02.705419-03	277	277 - (2025-08-28)-(CCBN)-(Orgânico)-(120)	1	[{"added": {}}]	22	1
567	2025-08-29 14:09:13.775771-03	278	278 - (2025-08-29)-(Aena)-(Misto)-(1000)	1	[{"added": {}}]	22	1
568	2025-08-29 14:42:01.231577-03	278	278 - (2025-08-29)-(Aena)-(Misto)-(640)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
569	2025-09-01 09:11:01.95604-03	279	279 - (2025-08-29)-(CCBN)-(Madeira)-(470)	1	[{"added": {}}]	22	1
570	2025-09-01 09:12:12.482744-03	280	280 - (2025-08-29)-(CCBN)-(RCC)-(900)	1	[{"added": {}}]	22	1
571	2025-09-01 09:14:09.555581-03	281	281 - (2025-08-29)-(Frigol)-(Cinzas)-(760)	1	[{"added": {}}]	22	1
572	2025-09-01 09:15:03.223817-03	282	282 - (2025-08-29)-(Frigol)-(Plástico)-(15720)	1	[{"added": {}}]	22	1
573	2025-09-01 09:15:12.795871-03	281	281 - (2025-08-29)-(Frigol)-(Cinzas)-(16480)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
574	2025-09-01 14:57:56.240998-03	283	283 - (2025-09-01)-(Sandvik)-(Papelão)-(230)	1	[{"added": {}}]	22	1
575	2025-09-01 14:59:04.888289-03	284	284 - (2025-09-01)-(Sandvik)-(Madeira)-(490)	1	[{"added": {}}]	22	1
576	2025-09-01 15:01:20.141348-03	285	285 - (2025-09-01)-(CCBN)-(Misto)-(390)	1	[{"added": {}}]	22	1
577	2025-09-01 15:10:33.922521-03	286	286 - (2025-09-01)-(Correias Mercúrio)-(Cavaco)-(26370)	1	[{"added": {}}]	22	1
578	2025-09-01 15:14:28.666404-03	287	287 - (2025-09-01)-(Sotreq - Parauapebas)-(Madeira)-(1850)	1	[{"added": {}}]	22	1
579	2025-09-01 15:24:14.501685-03	288	288 - (2025-09-01)-(Litucera)-(Misto)-(5740)	1	[{"added": {}}]	22	1
580	2025-09-01 16:33:35.321291-03	46	2025-09-01 - JBH0E45 - 12940 Kg	1	[{"added": {}}]	24	1
581	2025-09-01 17:22:46.695294-03	289	289 - (2025-09-01)-(Sandvik)-(Perigosos)-(1320)	1	[{"added": {}}]	22	1
582	2025-09-02 11:25:32.187941-03	21	Helbert A. Santos	1	[{"added": {}}]	20	1
583	2025-09-02 11:26:35.033346-03	19	PWQ9J14	1	[{"added": {}}]	26	1
584	2025-09-02 11:26:42.059038-03	290	290 - (2025-09-02)-(Leopel)-(None)-(20050)	1	[{"added": {}}]	22	1
585	2025-09-02 11:26:57.648369-03	290	290 - (2025-09-02)-(Leopel)-(Fardo de Papelão)-(20050)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
586	2025-09-02 11:36:24.241407-03	21	Helbert A. Santos	2	[{"changed": {"fields": ["Nome"]}}]	20	1
587	2025-09-02 11:37:04.241304-03	290	290 - (2025-09-02)-(Leopel)-(Fardo de Papelão)-(20050)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
588	2025-09-03 09:11:40.629636-03	291	291 - (2025-09-02)-(Condomínio Nova Vida)-(Misto)-(690)	1	[{"added": {}}]	22	1
589	2025-09-03 14:15:12.926043-03	292	292 - (2025-09-03)-(Friboi Frigorifico JBS)-(Cavaco)-(22580)	1	[{"added": {}}]	22	1
590	2025-09-03 14:21:20.263448-03	293	293 - (2025-09-03)-(OZ - Antas Norte)-(Misto)-(330)	1	[{"added": {}}]	22	1
591	2025-09-03 14:22:28.625876-03	294	294 - (2025-09-03)-(OZ - Antas Norte)-(Misto)-(510)	1	[{"added": {}}]	22	1
592	2025-09-04 14:21:18.537272-03	286	286 - (2025-09-01)-(Correias Mercúrio)-(Cavaco)-(26370)	2	[{"changed": {"fields": ["Motorista"]}}]	22	1
593	2025-09-04 14:31:14.509997-03	295	295 - (2025-09-03)-(Hidral Press)-(Perigosos)-(250)	1	[{"added": {}}]	22	1
594	2025-09-04 14:32:21.669425-03	296	296 - (2025-09-03)-(OZ - Pedra Branca)-(Perigosos)-(2290)	1	[{"added": {}}]	22	1
595	2025-09-04 14:38:33.790172-03	52	Reciclel Borrachas	1	[{"added": {}}]	19	1
596	2025-09-04 14:39:26.376519-03	297	297 - (2025-09-03)-(Reciclel Borrachas)-(Borracha Industrial)-(3720)	1	[{"added": {}}]	22	1
597	2025-09-04 14:45:11.51212-03	298	298 - (2025-09-04)-(Geosol)-(Misto)-(880)	1	[{"added": {}}]	22	1
598	2025-09-04 14:47:04.068681-03	299	299 - (2025-09-04)-(Cerâmica Carajás)-(Cavaco)-(24370)	1	[{"added": {}}]	22	1
599	2025-09-04 14:48:43.487298-03	300	300 - (2025-09-04)-(CCBN)-(Madeira)-(300)	1	[{"added": {}}]	22	1
600	2025-09-04 14:50:08.4033-03	300	300 - (2025-09-04)-(CCBN)-(Madeira)-(100)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
601	2025-09-04 14:50:43.467173-03	301	301 - (2025-09-04)-(CCBN)-(Misto)-(300)	1	[{"added": {}}]	22	1
602	2025-09-04 14:51:59.98585-03	302	302 - (2025-09-04)-(Sotreq - Parauapebas)-(Madeira)-(1600)	1	[{"added": {}}]	22	1
603	2025-09-04 14:52:53.32376-03	303	303 - (2025-09-04)-(Canopus Veículos)-(Misto)-(400)	1	[{"added": {}}]	22	1
604	2025-09-04 15:10:07.227801-03	304	304 - (2025-09-04)-(CKTR)-(Misto)-(420)	1	[{"added": {}}]	22	1
605	2025-09-04 15:16:48.168013-03	305	305 - (2025-09-04)-(Epiroc)-(Papelão)-(13250)	1	[{"added": {}}]	22	1
606	2025-09-04 15:40:41.276956-03	305	305 - (2025-09-04)-(Epiroc)-(Papelão)-(340)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
607	2025-09-04 15:42:37.409219-03	306	306 - (2025-09-04)-(Epiroc)-(Plástico)-(100)	1	[{"added": {}}]	22	1
608	2025-09-09 08:17:38.769786-03	307	307 - (2025-09-05)-(Friboi Frigorifico JBS)-(Cavaco)-(24180)	1	[{"added": {}}]	22	1
609	2025-09-09 08:23:02.164999-03	53	Tecnogera	1	[{"added": {}}]	19	1
610	2025-09-09 08:23:34.47493-03	308	308 - (2025-09-05)-(Tecnogera)-(Misto)-(390)	1	[{"added": {}}]	22	1
611	2025-09-09 08:26:13.495521-03	309	309 - (2025-09-05)-(Traterra)-(Perigosos)-(320)	1	[{"added": {}}]	22	1
612	2025-09-09 08:27:35.023611-03	310	310 - (2025-09-08)-(CCBN)-(Misto)-(370)	1	[{"added": {}}]	22	1
613	2025-09-09 08:28:36.279808-03	311	311 - (2025-09-08)-(CCBN)-(Madeira)-(190)	1	[{"added": {}}]	22	1
614	2025-09-09 08:36:17.898308-03	312	312 - (2025-09-05)-(Armac)-(Perigosos)-(420)	1	[{"added": {}}]	22	1
615	2025-09-09 08:36:55.031928-03	312	312 - (2025-09-04)-(Armac)-(Perigosos)-(420)	2	[{"changed": {"fields": ["Data"]}}]	22	1
616	2025-09-09 08:38:29.025168-03	313	313 - (2025-09-04)-(Armac)-(Misto)-(430)	1	[{"added": {}}]	22	1
617	2025-09-09 08:39:16.78211-03	314	314 - (2025-09-04)-(Armac)-(Papelão)-(60)	1	[{"added": {}}]	22	1
618	2025-09-09 14:54:18.336445-03	47	2025-09-09 - RWT4E53 - 21190 Kg	1	[{"added": {}}]	24	1
619	2025-09-09 17:15:47.494179-03	48	2025-09-09 - PRZ3D34 - 13540 Kg	1	[{"added": {}}]	24	1
620	2025-09-10 11:24:15.857021-03	315	315 - (2025-09-09)-(Hidral Press)-(Misto)-(480)	1	[{"added": {}}]	22	1
621	2025-09-10 11:25:54.310543-03	316	316 - (2025-09-09)-(Intertek)-(Misto)-(3380)	1	[{"added": {}}]	22	1
622	2025-09-10 11:26:46.696175-03	317	317 - (2025-09-09)-(Condomínio Nova Vida)-(Misto)-(990)	1	[{"added": {}}]	22	1
623	2025-09-10 11:28:38.556109-03	318	318 - (2025-09-09)-(FLSmidth)-(Misto)-(150)	1	[{"added": {}}]	22	1
624	2025-09-10 11:30:13.3586-03	319	319 - (2025-09-09)-(FLSmidth)-(Madeira)-(780)	1	[{"added": {}}]	22	1
625	2025-09-10 11:31:37.477723-03	320	320 - (2025-09-09)-(Partage Shopping)-(Papelão)-(2060)	1	[{"added": {}}]	22	1
626	2025-09-10 11:33:27.950482-03	321	321 - (2025-09-09)-(Cerâmica Carajás)-(Cavaco)-(24930)	1	[{"added": {}}]	22	1
627	2025-09-10 11:42:49.20216-03	54	Vale - Mina de Carajás	1	[{"added": {}}]	19	1
628	2025-09-10 11:45:37.180594-03	322	322 - (2025-09-09)-(Vale - Mina de Carajás)-(Orgânico)-(9410)	1	[{"added": {}}]	22	1
629	2025-09-10 14:24:31.374394-03	323	323 - (2025-09-10)-(Friboi Frigorifico JBS)-(Cavaco)-(27570)	1	[{"added": {}}]	22	1
630	2025-09-10 14:26:25.002621-03	324	324 - (2025-09-10)-(FLSmidth)-(Perigosos)-(1260)	1	[{"added": {}}]	22	1
631	2025-09-10 14:27:07.625386-03	325	325 - (2025-09-10)-(Sotreq - Parauapebas)-(Madeira)-(2130)	1	[{"added": {}}]	22	1
632	2025-09-10 14:56:06.743253-03	326	326 - (2025-09-10)-(Litucera)-(Misto)-(20010)	1	[{"added": {}}]	22	1
633	2025-09-10 14:56:20.103748-03	326	326 - (2025-09-10)-(Litucera)-(Misto)-(20010)	2	[{"changed": {"fields": ["Os", "Entrada"]}}]	22	1
634	2025-09-11 08:53:12.762068-03	326	326 - (2025-09-10)-(Litucera)-(Misto)-(6820)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
635	2025-09-11 08:56:17.768969-03	327	327 - (2025-09-10)-(KGR - Pátio 2)-(None)-(1480)	1	[{"added": {}}]	22	1
636	2025-09-11 08:56:32.05557-03	327	327 - (2025-09-10)-(KGR - Pátio 2)-(Misto)-(1480)	2	[{"changed": {"fields": ["Motorista", "Placa", "Res\\u00edduo"]}}]	22	1
637	2025-09-11 08:58:29.504133-03	328	328 - (2025-09-09)-(KGR - Pátio 2)-(Madeira)-(19290)	1	[{"added": {}}]	22	1
638	2025-09-11 09:00:16.477277-03	22	Jean M. Pinho	1	[{"added": {}}]	20	1
639	2025-09-11 09:00:28.218507-03	322	322 - (2025-09-09)-(Vale - Mina de Carajás)-(Orgânico)-(9410)	2	[{"changed": {"fields": ["Motorista"]}}]	22	1
640	2025-09-11 11:06:55.051245-03	49	2025-09-11 - JBH0E45 - 12900 Kg	1	[{"added": {}}]	24	1
641	2025-09-11 11:07:14.169799-03	50	2025-09-11 - JBH0E45 - 12890 Kg	1	[{"added": {}}]	24	1
642	2025-09-11 11:07:59.730362-03	51	2025-09-11 - RWW7D96 - 12100 Kg	1	[{"added": {}}]	24	1
643	2025-09-11 15:01:42.189765-03	55	Vale - S11D	1	[{"added": {}}]	19	1
644	2025-09-11 15:03:10.650305-03	329	329 - (2025-09-11)-(Vale - S11D)-(Orgânico)-(8420)	1	[{"added": {}}]	22	1
645	2025-09-11 15:03:21.151155-03	329	329 - (2025-09-11)-(Vale - S11D)-(Orgânico)-(8420)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
646	2025-09-11 15:04:17.248454-03	330	330 - (2025-09-11)-(Vale - S11D)-(Orgânico)-(9810)	1	[{"added": {}}]	22	1
647	2025-09-11 15:05:11.840791-03	20	TVX4I75	1	[{"added": {}}]	26	1
648	2025-09-11 15:05:13.81558-03	268	268 - (2025-08-27)-(Civil Master)-(Borracha Industrial)-(1430)	2	[{"changed": {"fields": ["Placa"]}}]	22	1
649	2025-09-11 15:05:28.900368-03	297	297 - (2025-09-03)-(Reciclel Borrachas)-(Borracha Industrial)-(3720)	2	[{"changed": {"fields": ["Placa"]}}]	22	1
650	2025-09-11 15:09:14.296079-03	330	330 - (2025-09-10)-(Vale - S11D)-(Orgânico)-(9810)	2	[{"changed": {"fields": ["Data"]}}]	22	1
651	2025-09-11 15:09:20.284425-03	329	329 - (2025-09-10)-(Vale - S11D)-(Orgânico)-(8420)	2	[{"changed": {"fields": ["Data"]}}]	22	1
652	2025-09-11 15:10:53.154021-03	331	331 - (2025-09-10)-(OZ - Antas Norte)-(Misto)-(410)	1	[{"added": {}}]	22	1
653	2025-09-11 15:12:24.38266-03	332	332 - (2025-09-11)-(Traterra)-(Perigosos)-(310)	1	[{"added": {}}]	22	1
654	2025-09-11 15:25:50.047045-03	334	334 - (2025-09-11)-(Cerâmica Carajás)-(Cavaco)-(21060)	1	[{"added": {}}]	22	1
655	2025-09-11 15:26:04.105681-03	334	334 - (2025-09-11)-(Cerâmica Carajás)-(Cavaco)-(29260)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
656	2025-09-11 15:37:01.601027-03	335	335 - (2025-09-09)-(KGR - Pátio 2)-(Madeira)-(19290)	1	[{"added": {}}]	22	1
657	2025-09-11 15:37:39.465431-03	335	335 - (2025-09-09)-(KGR - Pátio 2)-(Madeira)-(19290)	3		22	1
658	2025-09-12 08:27:13.698093-03	326	326 - (2025-09-10)-(Litucera)-(Misto)-(6820)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
659	2025-09-17 11:53:00.035597-03	336	336 - (2025-09-16)-(Vale - Salobo)-(Madeira)-(2590)	1	[{"added": {}}]	22	1
660	2025-09-19 08:35:31.046139-03	337	337 - (2025-09-11)-(Geosol)-(Perigosos)-(400)	1	[{"added": {}}]	22	1
661	2025-09-19 08:37:49.420158-03	23	Wanderson G. M. Souza	1	[{"added": {}}]	20	1
662	2025-09-19 08:38:46.000623-03	338	338 - (2025-09-11)-(Esco)-(Madeira)-(310)	1	[{"added": {}}]	22	1
663	2025-09-19 08:45:58.611353-03	339	339 - (2025-09-12)-(Traterra)-(Misto)-(400)	1	[{"added": {}}]	22	1
664	2025-09-19 08:47:38.643854-03	340	340 - (2025-09-12)-(Traterra)-(Papelão)-(140)	1	[{"added": {}}]	22	1
665	2025-09-19 08:49:35.358838-03	341	341 - (2025-09-12)-(Sotreq - Parauapebas)-(Madeira)-(900)	1	[{"added": {}}]	22	1
666	2025-09-19 08:51:04.118692-03	342	342 - (2025-09-12)-(Litucera)-(Misto)-(6860)	1	[{"added": {}}]	22	1
667	2025-09-19 08:51:46.094629-03	342	342 - (2025-09-12)-(Litucera)-(Misto)-(6860)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
668	2025-09-19 08:53:27.510669-03	343	343 - (2025-09-12)-(Plangecon)-(Misto)-(230)	1	[{"added": {}}]	22	1
669	2025-09-19 08:54:45.070205-03	344	344 - (2025-09-12)-(Plangecon)-(Papelão)-(60)	1	[{"added": {}}]	22	1
670	2025-09-19 08:55:30.129222-03	345	345 - (2025-09-12)-(Plangecon)-(Plástico)-(150)	1	[{"added": {}}]	22	1
671	2025-09-19 08:56:51.393469-03	346	346 - (2025-09-12)-(Traterra)-(Sucata Metálica Ferrosa)-(2730)	1	[{"added": {}}]	22	1
672	2025-09-19 09:01:51.721827-03	347	347 - (2025-09-12)-(Sotreq - Canaã)-(Misto)-(100)	1	[{"added": {}}]	22	1
673	2025-09-19 09:02:39.635434-03	348	348 - (2025-09-12)-(Sotreq - Canaã)-(Papelão)-(970)	1	[{"added": {}}]	22	1
674	2025-09-19 09:13:39.752525-03	349	349 - (2025-09-12)-(Sotreq - Canaã)-(Plástico)-(100)	1	[{"added": {}}]	22	1
675	2025-09-19 09:15:49.448207-03	350	350 - (2025-09-15)-(KGR - Pátio 2)-(Madeira)-(17440)	1	[{"added": {}}]	22	1
676	2025-09-19 09:17:06.667495-03	351	351 - (2025-09-15)-(KGR - Pátio 2)-(Madeira)-(17500)	1	[{"added": {}}]	22	1
677	2025-09-19 09:19:35.097294-03	352	352 - (2025-09-15)-(Canopus Veículos)-(Misto)-(300)	1	[{"added": {}}]	22	1
678	2025-09-19 09:21:55.767333-03	353	353 - (2025-09-15)-(Friboi Frigorifico JBS)-(Cavaco)-(24900)	1	[{"added": {}}]	22	1
679	2025-09-19 09:24:10.351751-03	354	354 - (2025-09-15)-(CCBN)-(Misto)-(720)	1	[{"added": {}}]	22	1
680	2025-09-19 09:27:01.054519-03	355	355 - (2025-09-15)-(VIX Ambiental)-(Perigosos)-(12970)	1	[{"added": {}}]	22	1
681	2025-09-19 09:30:40.581595-03	356	356 - (2025-09-16)-(Aena)-(Misto)-(730)	1	[{"added": {}}]	22	1
682	2025-09-19 09:31:56.256118-03	357	357 - (2025-09-16)-(Condomínio Nova Vida)-(Misto)-(720)	1	[{"added": {}}]	22	1
683	2025-09-19 09:33:51.832865-03	358	358 - (2025-09-17)-(Intertek)-(Misto)-(3500)	1	[{"added": {}}]	22	1
684	2025-09-19 09:36:36.525789-03	359	359 - (2025-09-17)-(Sotreq - Parauapebas)-(Madeira)-(2180)	1	[{"added": {}}]	22	1
685	2025-09-19 09:36:45.37052-03	359	359 - (2025-09-17)-(Sotreq - Parauapebas)-(Madeira)-(2180)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
686	2025-09-19 09:38:19.673255-03	360	360 - (2025-09-17)-(Cerâmica Carajás)-(Cavaco)-(24880)	1	[{"added": {}}]	22	1
687	2025-09-19 09:39:53.734313-03	361	361 - (2025-09-17)-(Geominas)-(RCC)-(660)	1	[{"added": {}}]	22	1
688	2025-09-19 09:41:22.674374-03	362	362 - (2025-09-17)-(Geominas)-(Madeira)-(320)	1	[{"added": {}}]	22	1
689	2025-09-19 09:42:50.430775-03	363	363 - (2025-09-17)-(Sotreq - Parauapebas)-(Sucata Metálica Ferrosa)-(13400)	1	[{"added": {}}]	22	1
690	2025-09-19 09:43:26.625792-03	363	363 - (2025-09-17)-(Sotreq - Parauapebas)-(Sucata Metálica Ferrosa)-(13400)	2	[{"changed": {"fields": ["Os"]}}]	22	1
691	2025-09-19 09:47:17.00762-03	364	364 - (2025-09-17)-(Sandvik)-(Papelão)-(210)	1	[{"added": {}}]	22	1
692	2025-09-19 09:48:09.093892-03	365	365 - (2025-09-17)-(Sandvik)-(Madeira)-(800)	1	[{"added": {}}]	22	1
693	2025-09-19 09:49:52.001324-03	366	366 - (2025-09-18)-(Esco)-(Madeira)-(360)	1	[{"added": {}}]	22	1
694	2025-09-19 09:55:04.177792-03	24	Zaqueu P. Conceição	1	[{"added": {}}]	20	1
695	2025-09-19 09:55:30.024012-03	21	QQZ7F05	1	[{"added": {}}]	26	1
696	2025-09-19 09:56:40.889305-03	367	367 - (2025-09-18)-(Vale - Salobo)-(Plástico)-(1740)	1	[{"added": {}}]	22	1
697	2025-09-19 10:07:08.311397-03	368	368 - (2025-09-18)-(Esco)-(Madeira)-(430)	1	[{"added": {}}]	22	1
698	2025-09-19 10:10:35.282508-03	369	369 - (2025-09-18)-(Esco)-(Madeira)-(400)	1	[{"added": {}}]	22	1
699	2025-09-19 10:12:36.244215-03	370	370 - (2025-09-18)-(Canopus Veículos)-(Misto)-(110)	1	[{"added": {}}]	22	1
700	2025-09-19 10:17:32.303103-03	371	371 - (2025-09-19)-(Vale - Salobo)-(Plástico)-(1540)	1	[{"added": {}}]	22	1
701	2025-09-19 10:21:25.995522-03	25	Luciano S. Menedes	1	[{"added": {}}]	20	1
702	2025-09-19 10:22:53.920334-03	22	SZJ0E10	1	[{"added": {}}]	26	1
703	2025-09-19 10:23:30.744277-03	372	372 - (2025-09-19)-(C.A.W.)-(RCC)-(2660)	1	[{"added": {}}]	22	1
704	2025-09-19 10:24:49.389255-03	373	373 - (2025-09-19)-(Geosol)-(Misto)-(10860)	1	[{"added": {}}]	22	1
705	2025-09-19 11:09:45.770925-03	52	2025-09-19 - SZJ0E10 - 12150 Kg	1	[{"added": {}}]	24	1
706	2025-09-19 11:10:04.804487-03	53	2025-09-19 - NSZ4472 - 9950 Kg	1	[{"added": {}}]	24	1
707	2025-09-24 09:48:19.786347-03	56	Sapatinho de Luxo	1	[{"added": {}}]	19	1
708	2025-09-24 09:48:55.134182-03	373	373 - (2025-09-19)-(Geosol)-(Misto)-(910)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
709	2025-09-24 09:50:42.33083-03	374	374 - (2025-09-19)-(KGR - Pátio 2)-(Madeira)-(17870)	1	[{"added": {}}]	22	1
710	2025-09-24 09:51:26.359806-03	23	QVW5F45	1	[{"added": {}}]	26	1
711	2025-09-24 09:51:28.33832-03	374	374 - (2025-09-19)-(KGR - Pátio 2)-(Madeira)-(17870)	2	[{"changed": {"fields": ["Placa"]}}]	22	1
712	2025-09-24 09:52:57.271614-03	375	375 - (2025-09-19)-(KGR - Pátio 2)-(Madeira)-(13110)	1	[{"added": {}}]	22	1
713	2025-09-24 09:54:28.786868-03	376	376 - (2025-09-19)-(Sapatinho de Luxo)-(Misto)-(360)	1	[{"added": {}}]	22	1
714	2025-09-24 09:56:45.091787-03	377	377 - (2025-09-22)-(Friboi Frigorifico JBS)-(Cavaco)-(26280)	1	[{"added": {}}]	22	1
715	2025-09-24 09:59:05.549043-03	57	Truck Service	1	[{"added": {}}]	19	1
716	2025-09-24 10:00:02.365707-03	378	378 - (2025-09-22)-(Truck Service)-(Misto)-(170)	1	[{"added": {}}]	22	1
717	2025-09-24 10:02:24.548733-03	379	379 - (2025-09-23)-(Epiroc)-(Papelão)-(190)	1	[{"added": {}}]	22	1
718	2025-09-24 10:04:58.896686-03	380	380 - (2025-09-23)-(Epiroc)-(Plástico)-(90)	1	[{"added": {}}]	22	1
719	2025-09-24 10:05:23.898877-03	380	380 - (2025-09-23)-(Epiroc)-(Plástico)-(56)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
720	2025-09-24 10:06:26.358443-03	381	381 - (2025-09-23)-(Plangecon)-(Perigosos)-(720)	1	[{"added": {}}]	22	1
721	2025-09-24 10:07:49.440821-03	382	382 - (2025-09-23)-(C.A.W.)-(Madeira)-(660)	1	[{"added": {}}]	22	1
722	2025-09-24 10:09:55.690008-03	383	383 - (2025-09-23)-(Epiroc)-(Papelão)-(120)	1	[{"added": {}}]	22	1
723	2025-09-24 10:11:07.140421-03	384	384 - (2025-09-23)-(Epiroc)-(Madeira)-(480)	1	[{"added": {}}]	22	1
724	2025-09-24 10:12:18.34174-03	385	385 - (2025-09-23)-(KGR - Pátio 2)-(Madeira)-(13310)	1	[{"added": {}}]	22	1
725	2025-09-24 10:13:31.077544-03	386	386 - (2025-09-23)-(KGR - Pátio 2)-(Madeira)-(12790)	1	[{"added": {}}]	22	1
726	2025-09-24 10:15:14.867533-03	387	387 - (2025-09-23)-(Geosol)-(Misto de CSAO)-(2800)	1	[{"added": {}}]	22	1
727	2025-09-24 10:16:12.617065-03	388	388 - (2025-09-23)-(OZ - Antas Norte)-(Misto)-(640)	1	[{"added": {}}]	22	1
728	2025-09-24 10:27:37.665658-03	389	389 - (2025-09-23)-(Vale - Mina de Carajás)-(Orgânico)-(9750)	1	[{"added": {}}]	22	1
729	2025-09-24 10:32:41.145931-03	375	375 - (2025-09-19)-(KGR - Pátio 2)-(Madeira)-(13110)	2	[{"changed": {"fields": ["Placa"]}}]	22	1
730	2025-09-24 10:42:58.021349-03	390	390 - (2025-09-24)-(FLSmidth)-(Misto)-(80)	1	[{"added": {}}]	22	1
731	2025-09-24 10:44:06.848826-03	391	391 - (2025-09-24)-(FLSmidth)-(Papelão)-(100)	1	[{"added": {}}]	22	1
732	2025-09-24 10:54:48.212805-03	392	392 - (2025-09-24)-(Litucera)-(Misto)-(10240)	1	[{"added": {}}]	22	1
733	2025-09-24 10:55:16.497889-03	392	392 - (2025-09-24)-(Litucera)-(Misto)-(10240)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
734	2025-09-24 18:25:43.014499-03	393	393 - (2025-09-24)-(VIX Ambiental)-(Perigosos)-(11110)	1	[{"added": {}}]	22	1
735	2025-09-25 08:14:50.92383-03	394	394 - (2025-09-24)-(Sotreq - Parauapebas)-(Madeira)-(2380)	1	[{"added": {}}]	22	1
736	2025-09-25 08:18:21.375244-03	395	395 - (2025-09-24)-(PA PME Gabinete do Comando Geral)-(Misto)-(350)	1	[{"added": {}}]	22	1
737	2025-09-25 08:18:31.600459-03	394	394 - (2025-09-24)-(Sotreq - Parauapebas)-(Madeira)-(2380)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
738	2025-09-25 08:19:38.353549-03	396	396 - (2025-09-24)-(Condomínio Nova Vida)-(Misto)-(950)	1	[{"added": {}}]	22	1
739	2025-09-25 08:23:23.386654-03	397	397 - (2025-09-24)-(OZ - Pedra Branca)-(Perigosos)-(2620)	1	[{"added": {}}]	22	1
740	2025-10-03 08:36:42.009089-03	398	398 - (2025-10-24)-(Geosol)-(Misto de CSAO)-(2450)	1	[{"added": {}}]	22	1
741	2025-10-03 08:37:09.539243-03	398	398 - (2025-09-24)-(Geosol)-(Misto de CSAO)-(2450)	2	[{"changed": {"fields": ["Data"]}}]	22	1
742	2025-10-03 08:47:14.32477-03	399	399 - (2025-09-25)-(Vale - S11D)-(Orgânico)-(10930)	1	[{"added": {}}]	22	1
743	2025-10-03 08:48:53.318485-03	400	400 - (2025-09-25)-(Canopus Veículos)-(Misto)-(210)	1	[{"added": {}}]	22	1
744	2025-10-03 08:51:03.474927-03	401	401 - (2025-09-25)-(KGR - Pátio 2)-(Madeira)-(13220)	1	[{"added": {}}]	22	1
745	2025-10-03 08:52:41.337229-03	402	402 - (2025-09-25)-(Armac)-(Misto)-(340)	1	[{"added": {}}]	22	1
746	2025-10-03 08:53:43.221886-03	403	403 - (2025-10-25)-(Armac)-(Perigosos)-(710)	1	[{"added": {}}]	22	1
747	2025-10-03 08:53:58.318471-03	403	403 - (2025-09-25)-(Armac)-(Perigosos)-(710)	2	[{"changed": {"fields": ["Data"]}}]	22	1
748	2025-10-03 08:55:59.448247-03	404	404 - (2025-09-25)-(Armac)-(Misto)-(210)	1	[{"added": {}}]	22	1
749	2025-10-03 09:00:32.557355-03	405	405 - (2025-09-25)-(Traterra)-(Perigosos)-(480)	1	[{"added": {}}]	22	1
750	2025-10-03 09:03:35.510231-03	406	406 - (2025-10-25)-(Vale - Mina de Carajás)-(Orgânico)-(9810)	1	[{"added": {}}]	22	1
751	2025-10-03 09:03:51.436448-03	406	406 - (2025-09-25)-(Vale - Mina de Carajás)-(Orgânico)-(9810)	2	[{"changed": {"fields": ["Data"]}}]	22	1
752	2025-10-03 09:06:05.66208-03	407	407 - (2025-09-26)-(Frigol)-(Plástico)-(2520)	1	[{"added": {}}]	22	1
753	2025-10-03 09:07:23.472521-03	408	408 - (2025-09-26)-(Traterra)-(Misto)-(550)	1	[{"added": {}}]	22	1
754	2025-10-03 09:08:42.139553-03	409	409 - (2025-09-26)-(Aena)-(Misto)-(450)	1	[{"added": {}}]	22	1
755	2025-10-03 09:09:59.551927-03	410	410 - (2025-09-26)-(Friboi Frigorifico JBS)-(Cavaco)-(27680)	1	[{"added": {}}]	22	1
756	2025-10-03 09:11:03.641614-03	26	Felipe Sousa	1	[{"added": {}}]	20	1
757	2025-10-03 09:11:46.668424-03	8	Caminhão Tanque	1	[{"added": {}}]	27	1
758	2025-10-03 09:11:51.60981-03	24	ETV6H81	1	[{"added": {}}]	26	1
759	2025-10-03 09:12:13.068923-03	411	411 - (2025-09-26)-(Tasa Lubrificantes)-(Óleo)-(1160)	1	[{"added": {}}]	22	1
760	2025-10-03 09:18:29.180429-03	412	412 - (2025-09-29)-(Intertek)-(Pó de Amostra)-(5550)	1	[{"added": {}}]	22	1
761	2025-10-03 09:19:39.47752-03	413	413 - (2025-09-29)-(Esco)-(Madeira)-(1000)	1	[{"added": {}}]	22	1
762	2025-10-03 09:25:25.303635-03	27	Jhonatas S. Nunes	1	[{"added": {}}]	20	1
763	2025-10-03 09:26:23.795065-03	414	414 - (2025-09-30)-(OZ - Antas Norte)-(Plástico)-(100)	1	[{"added": {}}]	22	1
764	2025-10-03 09:27:25.655662-03	415	415 - (2025-09-30)-(OZ - Antas Norte)-(Sucata Eletrônica)-(940)	1	[{"added": {}}]	22	1
765	2025-10-03 09:28:44.843628-03	416	416 - (2025-09-30)-(Condomínio Nova Vida)-(Misto)-(780)	1	[{"added": {}}]	22	1
766	2025-10-03 09:29:59.635512-03	417	417 - (2025-09-30)-(Partage Shopping)-(Papelão)-(3020)	1	[{"added": {}}]	22	1
767	2025-10-03 09:30:18.159689-03	416	416 - (2025-09-30)-(Condomínio Nova Vida)-(Misto)-(780)	2	[{"changed": {"fields": ["Os"]}}]	22	1
768	2025-10-03 09:32:11.541281-03	418	418 - (2025-09-30)-(Epiroc)-(Papelão)-(590)	1	[{"added": {}}]	22	1
769	2025-10-03 09:34:36.046626-03	419	419 - (2025-10-01)-(Sotreq - Parauapebas)-(Madeira)-(3300)	1	[{"added": {}}]	22	1
770	2025-10-03 09:36:17.259753-03	420	420 - (2025-10-01)-(Geosol)-(Misto)-(1060)	1	[{"added": {}}]	22	1
771	2025-10-03 09:38:50.187839-03	421	421 - (2025-10-02)-(Canopus Veículos)-(Misto)-(530)	1	[{"added": {}}]	22	1
772	2025-10-03 09:40:16.511695-03	422	422 - (2025-10-02)-(Sandvik)-(Papelão)-(210)	1	[{"added": {}}]	22	1
773	2025-10-03 09:40:59.250499-03	423	423 - (2025-10-02)-(Sandvik)-(Madeira)-(620)	1	[{"added": {}}]	22	1
774	2025-10-03 09:41:55.625714-03	424	424 - (2025-10-02)-(Sandvik)-(Plástico)-(170)	1	[{"added": {}}]	22	1
775	2025-10-03 09:43:19.324638-03	425	425 - (2025-10-02)-(Intertek)-(Pó de Amostra)-(2750)	1	[{"added": {}}]	22	1
776	2025-10-03 09:44:15.954658-03	426	426 - (2025-10-02)-(Sandvik)-(Perigosos)-(1280)	1	[{"added": {}}]	22	1
777	2025-10-03 09:45:14.619397-03	427	427 - (2025-10-02)-(Geominas)-(Misto)-(680)	1	[{"added": {}}]	22	1
778	2025-10-03 09:45:18.632239-03	427	427 - (2025-10-02)-(Geominas)-(Misto)-(680)	2	[{"changed": {"fields": ["Entrada"]}}]	22	1
779	2025-10-03 09:48:05.445359-03	428	428 - (2025-10-02)-(Litucera)-(Misto)-(9630)	1	[{"added": {}}]	22	1
780	2025-10-03 10:02:39.91586-03	402	402 - (2025-09-25)-(Armac)-(Plástico)-(340)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
781	2025-10-03 10:54:25.906469-03	429	429 - (2025-10-03)-(Energisa)-(Madeira)-(120)	1	[{"added": {}}]	22	1
782	2025-10-03 15:24:05.606428-03	430	430 - (2025-10-03)-(OZ - Antas Norte)-(Perigosos)-(450)	1	[{"added": {}}]	22	1
783	2025-10-03 15:25:37.314236-03	431	431 - (2025-10-03)-(OZ - Antas Norte)-(Misto de CSAO)-(3050)	1	[{"added": {}}]	22	1
784	2025-10-07 16:45:10.906473-03	432	432 - (2025-10-03)-(Vale - S11D)-(Orgânico)-(14160)	1	[{"added": {}}]	22	1
785	2025-10-07 17:03:09.110357-03	433	433 - (2025-10-03)-(Cerâmica Carajás)-(Cavaco)-(27180)	1	[{"added": {}}]	22	1
786	2025-10-07 17:06:39.587601-03	434	434 - (2025-10-06)-(Rip - Escritório)-(Misto)-(430)	1	[{"added": {}}]	22	1
787	2025-10-07 17:07:31.758771-03	435	435 - (2025-10-06)-(Rip - Galpão)-(Misto)-(530)	1	[{"added": {}}]	22	1
788	2025-10-07 17:15:13.019236-03	436	436 - (2025-10-07)-(Plangecon)-(Papelão)-(60)	1	[{"added": {}}]	22	1
789	2025-10-07 17:17:03.422588-03	437	437 - (2025-10-07)-(Plangecon)-(Plástico)-(120)	1	[{"added": {}}]	22	1
790	2025-10-07 17:18:17.104176-03	438	438 - (2025-10-07)-(Friboi Frigorifico JBS)-(Cavaco)-(25070)	1	[{"added": {}}]	22	1
791	2025-10-07 17:19:18.341385-03	439	439 - (2025-10-07)-(Condomínio Nova Vida)-(Misto)-(770)	1	[{"added": {}}]	22	1
792	2025-10-07 17:20:45.776826-03	440	440 - (2025-10-07)-(Intertek)-(Pó de Amostra)-(1520)	1	[{"added": {}}]	22	1
793	2025-10-07 17:24:56.728379-03	441	441 - (2025-10-07)-(Tecnoloc)-(Perigosos)-(400)	1	[{"added": {}}]	22	1
794	2025-10-08 16:00:28.24515-03	442	442 - (2025-10-07)-(KGR - Pátio 2)-(Misto)-(1700)	1	[{"added": {}}]	22	1
795	2025-10-08 16:02:27.984297-03	443	443 - (2025-10-08)-(Rip - Galpão)-(RCC)-(3640)	1	[{"added": {}}]	22	1
796	2025-10-08 16:04:11.212942-03	444	444 - (2025-10-08)-(Litucera)-(Misto)-(10040)	1	[{"added": {}}]	22	1
797	2025-10-08 17:39:35.997552-03	445	445 - (2025-10-08)-(Sotreq - Canaã)-(Papelão)-(680)	1	[{"added": {}}]	22	1
798	2025-10-10 14:53:06.015146-03	446	446 - (2025-10-10)-(Litucera)-(Misto)-(8580)	1	[{"added": {}}]	22	1
799	2025-10-13 11:13:12.247637-03	447	447 - (2025-10-08)-(KGR - Base Matriz)-(Madeira)-(320)	1	[{"added": {}}]	22	1
800	2025-10-13 11:14:31.103009-03	448	448 - (2025-10-08)-(KGR - Base Matriz)-(Sucata Metálica Ferrosa)-(810)	1	[{"added": {}}]	22	1
801	2025-10-13 11:17:57.52053-03	449	449 - (2025-10-08)-(Sotreq - Canaã)-(Papelão)-(680)	1	[{"added": {}}]	22	1
802	2025-10-13 11:18:46.290565-03	450	450 - (2025-10-09)-(Sotreq - Canaã)-(Madeira)-(1380)	1	[{"added": {}}]	22	1
803	2025-10-13 11:18:58.795749-03	450	450 - (2025-10-08)-(Sotreq - Canaã)-(Madeira)-(1380)	2	[{"changed": {"fields": ["Data"]}}]	22	1
804	2025-10-13 11:19:53.303109-03	451	451 - (2025-10-08)-(OZ - Antas Norte)-(Misto)-(640)	1	[{"added": {}}]	22	1
805	2025-10-13 11:20:51.37754-03	452	452 - (2025-10-08)-(Epiroc)-(Plástico)-(60)	1	[{"added": {}}]	22	1
806	2025-10-13 11:21:59.493531-03	453	453 - (2025-10-08)-(Epiroc)-(Papelão)-(150)	1	[{"added": {}}]	22	1
807	2025-10-13 11:23:11.263219-03	28	Rivaldo A. Sousa	1	[{"added": {}}]	20	1
808	2025-10-13 11:24:03.80947-03	454	454 - (2025-10-09)-(Sotreq - Parauapebas)-(Madeira)-(2390)	1	[{"added": {}}]	22	1
809	2025-10-13 11:25:04.035881-03	455	455 - (2025-10-09)-(Sotreq - Canaã)-(Papelão)-(230)	1	[{"added": {}}]	22	1
810	2025-10-13 11:25:54.633484-03	456	456 - (2025-10-09)-(Canopus Veículos)-(Misto)-(30)	1	[{"added": {}}]	22	1
811	2025-10-13 11:27:32.57641-03	457	457 - (2025-10-09)-(Sotreq - Canaã)-(Sucata Metálica Ferrosa)-(800)	1	[{"added": {}}]	22	1
812	2025-10-13 11:28:10.593222-03	458	458 - (2025-10-09)-(Sotreq - Canaã)-(Borracha Industrial)-(330)	1	[{"added": {}}]	22	1
813	2025-10-13 11:29:52.027352-03	459	459 - (2025-10-09)-(Sotreq - Canaã)-(Plástico)-(170)	1	[{"added": {}}]	22	1
814	2025-10-13 11:30:33.105606-03	460	460 - (2025-10-09)-(Sotreq - Canaã)-(Misto)-(220)	1	[{"added": {}}]	22	1
815	2025-10-13 11:33:20.11945-03	461	461 - (2025-10-10)-(Hidral Press)-(Misto)-(360)	1	[{"added": {}}]	22	1
816	2025-10-13 14:25:28.96898-03	462	462 - (2025-10-13)-(Aena)-(Misto)-(5900)	1	[{"added": {}}]	22	1
817	2025-10-13 17:30:39.981282-03	462	462 - (2025-10-13)-(Aena)-(Misto)-(820)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
818	2025-10-13 17:31:06.255747-03	462	462 - (2025-10-13)-(Aena)-(Misto)-(680)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
819	2025-10-14 09:26:18.629402-03	463	463 - (2025-10-14)-(VIX Ambiental)-(Perigosos)-(15370)	1	[{"added": {}}]	22	1
820	2025-10-14 09:44:04.916677-03	464	464 - (2025-10-14)-(Condomínio Nova Vida)-(Misto)-(680)	1	[{"added": {}}]	22	1
821	2025-10-14 09:44:50.980737-03	54	2025-10-14 - RWW7D96 - 12660 Kg	1	[{"added": {}}]	24	1
822	2025-10-14 17:37:36.987303-03	465	465 - (2025-10-14)-(Geosol)-(Perigosos)-(130)	1	[{"added": {}}]	22	1
823	2025-10-14 17:40:25.076625-03	10	Misto de Perigosos	2	[{"changed": {"fields": ["Nome"]}}]	23	1
824	2025-10-14 17:41:35.64897-03	466	466 - (2025-10-14)-(Geosol)-(Misto de Perigosos)-(7470)	1	[{"added": {}}]	22	1
825	2025-10-14 17:50:56.371325-03	466	466 - (2025-10-14)-(Geosol)-(Misto de Perigosos)-(900)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
826	2025-10-14 17:51:53.815559-03	55	2025-10-14 - SCA9I45 - 6570 Kg	1	[{"added": {}}]	24	1
827	2025-10-16 10:00:46.780667-03	467	467 - (2025-10-16)-(Friboi Frigorifico JBS)-(Cavaco)-(23900)	1	[{"added": {}}]	22	1
828	2025-10-16 10:02:15.79789-03	3	Caminhão Roll On/Off	2	[{"changed": {"fields": ["Nome"]}}]	27	1
829	2025-10-16 10:50:12.438102-03	467	467 - (2025-10-16)-(Friboi Frigorifico JBS)-(Cavaco)-(23900)	2	[{"changed": {"fields": ["Entrada"]}}]	22	1
830	2025-10-16 10:50:48.732661-03	468	468 - (2025-10-16)-(Geosol)-(Misto)-(1320)	1	[{"added": {}}]	22	1
831	2025-10-16 15:16:47.31454-03	469	469 - (2025-10-16)-(Canopus Veículos)-(Misto)-(130)	1	[{"added": {}}]	22	1
832	2025-10-16 15:45:46.428118-03	9	Alpino	2	[{"changed": {"fields": ["Ativo"]}}]	20	1
833	2025-10-16 15:47:49.58216-03	17	André G. Silverio	2	[{"changed": {"fields": ["Ativo"]}}]	20	1
834	2025-10-16 15:47:53.801371-03	16	Aparecido D. Xavier	2	[{"changed": {"fields": ["Ativo"]}}]	20	1
835	2025-10-16 15:48:29.291322-03	4	David N. Muniz	2	[{"changed": {"fields": ["Ativo"]}}]	20	1
836	2025-10-16 15:48:41.899515-03	18	Evando M. Silva	2	[{"changed": {"fields": ["Nome"]}}]	20	1
837	2025-10-16 15:48:47.404494-03	18	Evando M. Silva	2	[{"changed": {"fields": ["Ativo"]}}]	20	1
838	2025-10-16 15:48:53.804249-03	26	Felipe Sousa	2	[{"changed": {"fields": ["Ativo"]}}]	20	1
839	2025-10-16 15:48:59.406142-03	21	Helbert A. Santos	2	[{"changed": {"fields": ["Ativo"]}}]	20	1
840	2025-10-16 15:49:06.763534-03	20	Iranilson C. Aroucha	2	[{"changed": {"fields": ["Ativo"]}}]	20	1
841	2025-10-16 15:49:14.681424-03	2	José R. Souza	2	[{"changed": {"fields": ["Ativo"]}}]	20	1
842	2025-10-16 15:49:27.632937-03	1	Mauricio A. Souza	2	[{"changed": {"fields": ["Ativo"]}}]	20	1
843	2025-10-16 15:49:40.556602-03	8	Ricardo L. Silva	2	[{"changed": {"fields": ["Ativo"]}}]	20	1
844	2025-10-16 15:49:45.689125-03	10	Vitor H. R. Freitas	2	[{"changed": {"fields": ["Ativo"]}}]	20	1
845	2025-10-16 15:49:52.17629-03	11	Luiz C. Silva	2	[{"changed": {"fields": ["Ativo"]}}]	20	1
846	2025-10-16 15:50:01.598533-03	12	Walter P. Rodrigues	2	[{"changed": {"fields": ["Ativo"]}}]	20	1
847	2025-10-16 15:50:08.031182-03	13	Júlio R. S. Morais	2	[{"changed": {"fields": ["Ativo"]}}]	20	1
848	2025-10-16 15:50:14.021459-03	14	Leandro A. Araújo	2	[{"changed": {"fields": ["Ativo"]}}]	20	1
849	2025-10-16 15:50:26.927246-03	24	Zaqueu P. Conceição	2	[{"changed": {"fields": ["Ativo"]}}]	20	1
850	2025-10-16 15:51:32.166397-03	15	Marcos J. M. Costa	2	[{"changed": {"fields": ["Ativo"]}}]	20	1
851	2025-10-16 16:39:01.333648-03	470	470 - (2025-10-16)-(OZ - Antas Norte)-(Misto)-(810)	1	[{"added": {}}]	22	1
852	2025-10-16 17:35:35.022318-03	471	471 - (2025-10-16)-(Sandvik)-(Misto de Perigosos)-(1330)	1	[{"added": {}}]	22	1
853	2025-10-17 09:07:39.441195-03	56	2025-10-16 - NSZ4472 - 10000 Kg	1	[{"added": {}}]	24	1
854	2025-10-17 09:08:00.084749-03	57	2025-10-16 - NSZ4472 - 9460 Kg	1	[{"added": {}}]	24	1
855	2025-10-17 09:08:32.955659-03	58	2025-10-16 - RWW7D96 - 13310 Kg	1	[{"added": {}}]	24	1
856	2025-10-17 09:09:00.247027-03	59	2025-10-16 - SCA9I45 - 6830 Kg	1	[{"added": {}}]	24	1
857	2025-10-17 10:04:12.388317-03	472	472 - (2025-10-17)-(Rip - Galpão)-(RCC)-(1310)	1	[{"added": {}}]	22	1
858	2025-10-17 10:05:03.84343-03	60	2025-10-17 - RWW7D96 - 12830 Kg	1	[{"added": {}}]	24	1
859	2025-10-17 10:05:15.364566-03	472	472 - (2025-10-17)-(Rip - Galpão)-(RCC)-(1310)	2	[{"changed": {"fields": ["Placa"]}}]	22	1
860	2025-10-17 11:12:56.431555-03	473	473 - (2025-10-17)-(Sotreq - Parauapebas)-(Madeira)-(1560)	1	[{"added": {}}]	22	1
861	2025-10-17 14:25:03.484524-03	58	ISL Rio Verde	1	[{"added": {}}]	19	1
862	2025-10-17 14:25:52.479657-03	474	474 - (2025-10-17)-(ISL Rio Verde)-(Misto de CSAO)-(460)	1	[{"added": {}}]	22	1
863	2025-10-17 14:27:04.243838-03	475	475 - (2025-10-17)-(Partage Shopping)-(Papelão)-(2730)	1	[{"added": {}}]	22	1
864	2025-10-17 14:27:27.972838-03	473	473 - (2025-10-17)-(Sotreq - Parauapebas)-(Madeira)-(1560)	2	[{"changed": {"fields": ["Os"]}}]	22	1
865	2025-10-17 17:59:53.128439-03	476	476 - (2025-10-17)-(Esco)-(Madeira)-(410)	1	[{"added": {}}]	22	1
866	2025-10-20 08:11:05.574467-03	476	476 - (2025-10-17)-(Esco)-(Madeira)-(410)	2	[{"changed": {"fields": ["Os"]}}]	22	1
867	2025-10-20 10:56:56.211033-03	477	477 - (2025-10-20)-(CKTR)-(Misto)-(410)	1	[{"added": {}}]	22	1
868	2025-10-20 10:57:41.678309-03	478	478 - (2025-10-20)-(Sotreq - Parauapebas)-(RCC)-(1000)	1	[{"added": {}}]	22	1
869	2025-10-21 09:52:57.329425-03	479	479 - (2025-10-20)-(Epiroc)-(Papelão)-(270)	1	[{"added": {}}]	22	1
870	2025-10-21 09:54:11.799992-03	480	480 - (2025-10-20)-(Sotreq - Parauapebas)-(Madeira)-(1970)	1	[{"added": {}}]	22	1
871	2025-10-21 09:55:19.834415-03	481	481 - (2025-10-20)-(Sotreq - Parauapebas)-(Pneu)-(990)	1	[{"added": {}}]	22	1
872	2025-10-21 09:56:36.490156-03	482	482 - (2025-10-21)-(Condomínio Nova Vida)-(Misto)-(810)	1	[{"added": {}}]	22	1
873	2025-10-21 09:57:58.123605-03	483	483 - (2025-10-21)-(Friboi Frigorifico JBS)-(Cavaco)-(24370)	1	[{"added": {}}]	22	1
874	2025-10-21 15:19:46.132633-03	484	484 - (2025-10-21)-(Geosol)-(Misto de CSAO)-(1280)	1	[{"added": {}}]	22	1
875	2025-10-21 15:22:36.219486-03	485	485 - (2025-10-21)-(Sandvik)-(Papelão)-(200)	1	[{"added": {}}]	22	1
876	2025-10-21 16:25:25.662115-03	486	486 - (2025-10-21)-(Plangecon)-(Misto de Perigosos)-(1100)	1	[{"added": {}}]	22	1
877	2025-10-22 10:03:35.108571-03	487	487 - (2025-10-22)-(VIX Ambiental)-(Misto de Perigosos)-(11670)	1	[{"added": {}}]	22	1
878	2025-10-22 14:11:12.269901-03	488	488 - (2025-10-22)-(FLSmidth)-(Plástico)-(270)	1	[{"added": {}}]	22	1
879	2025-10-22 14:12:19.311607-03	489	489 - (2025-10-22)-(FLSmidth)-(Misto)-(170)	1	[{"added": {}}]	22	1
880	2025-10-22 15:56:10.688259-03	490	490 - (2025-10-22)-(FLSmidth)-(Madeira)-(240)	1	[{"added": {}}]	22	1
881	2025-10-22 15:57:03.994797-03	491	491 - (2025-10-22)-(FLSmidth)-(Papelão)-(120)	1	[{"added": {}}]	22	1
882	2025-10-22 15:58:20.418111-03	492	492 - (2025-10-22)-(FLSmidth)-(Misto de Perigosos)-(120)	1	[{"added": {}}]	22	1
883	2025-10-22 15:58:32.977877-03	492	492 - (2025-10-22)-(FLSmidth)-(Misto de Perigosos)-(6090)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
884	2025-10-22 16:03:11.521065-03	492	492 - (2025-10-22)-(FLSmidth)-(Misto de Perigosos)-(1010)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
885	2025-10-24 09:43:22.590257-03	493	493 - (2025-10-23)-(Canopus Veículos)-(Misto)-(120)	1	[{"added": {}}]	22	1
886	2025-10-24 09:45:16.100062-03	494	494 - (2025-10-23)-(OZ - Pedra Branca)-(Misto)-(1210)	1	[{"added": {}}]	22	1
887	2025-10-24 09:48:34.687538-03	495	495 - (2025-10-24)-(Plangecon)-(Plástico)-(160)	1	[{"added": {}}]	22	1
888	2025-10-24 09:49:34.81047-03	496	496 - (2025-10-24)-(Plangecon)-(Papelão)-(90)	1	[{"added": {}}]	22	1
889	2025-10-24 16:49:18.287253-03	497	497 - (2025-10-24)-(Sotreq - Parauapebas)-(Madeira)-(2120)	1	[{"added": {}}]	22	1
890	2025-10-24 16:51:15.64773-03	498	498 - (2025-10-24)-(Cerâmica Carajás)-(Cavaco)-(22240)	1	[{"added": {}}]	22	1
891	2025-10-24 16:53:52.311053-03	499	499 - (2025-10-24)-(KGR - Base Matriz)-(Madeira)-(360)	1	[{"added": {}}]	22	1
892	2025-10-24 16:57:40.142189-03	61	2025-10-24 - RWW7D96 - 12370 Kg	1	[{"added": {}}]	24	1
893	2025-10-24 16:58:34.548467-03	62	2025-10-24 - RWZ9B70 - 13000 Kg	1	[{"added": {}}]	24	1
894	2025-10-24 16:59:02.983489-03	63	2025-10-24 - RWW7D96 - 12640 Kg	1	[{"added": {}}]	24	1
895	2025-10-24 16:59:54.782536-03	64	2025-10-23 - RWW7D96 - 12330 Kg	1	[{"added": {}}]	24	1
896	2025-10-24 17:00:19.368465-03	65	2025-10-23 - RWW7D96 - 12410 Kg	1	[{"added": {}}]	24	1
897	2025-10-24 17:01:27.057271-03	66	2025-10-22 - RWW7D96 - 13420 Kg	1	[{"added": {}}]	24	1
898	2025-10-24 17:02:36.912883-03	67	2025-10-22 - MWI4I17 - 5080 Kg	1	[{"added": {}}]	24	1
899	2025-10-24 17:03:02.500008-03	68	2025-10-22 - RWW7D96 - 13260 Kg	1	[{"added": {}}]	24	1
900	2025-10-24 17:04:50.084231-03	69	2025-10-22 - PEM4D23 - 13740 Kg	1	[{"added": {}}]	24	1
901	2025-10-24 17:06:17.924441-03	70	2025-10-22 - PEM4D23 - 13350 Kg	1	[{"added": {}}]	24	1
902	2025-10-24 17:07:37.948531-03	71	2025-10-20 - QVW5F45 - 13920 Kg	1	[{"added": {}}]	24	1
903	2025-10-24 17:09:21.632136-03	72	2025-10-17 - RWZ9B70 - 11650 Kg	1	[{"added": {}}]	24	1
904	2025-10-24 17:10:17.690577-03	73	2025-10-09 - RWT4E53 - 13190 Kg	1	[{"added": {}}]	24	1
905	2025-10-24 17:12:21.566372-03	74	2025-09-30 - PEM4D23 - 11660 Kg	1	[{"added": {}}]	24	1
906	2025-10-24 17:15:18.960159-03	75	2025-09-17 - RWZ9B70 - 12970 Kg	1	[{"added": {}}]	24	1
907	2025-10-27 17:18:42.001427-03	500	500 - (2025-10-27)-(Aena)-(Misto)-(620)	1	[{"added": {}}]	22	1
908	2025-10-27 17:22:12.068136-03	501	501 - (2025-10-27)-(Traterra)-(Misto)-(650)	1	[{"added": {}}]	22	1
909	2025-10-27 17:23:08.50949-03	502	502 - (2025-10-27)-(Traterra)-(Papelão)-(80)	1	[{"added": {}}]	22	1
910	2025-10-29 15:11:36.298625-03	25	QWB4J56	1	[{"added": {}}]	26	1
911	2025-10-29 15:12:46.381769-03	30	Plástico Maleável	1	[{"added": {}}]	23	1
912	2025-10-29 15:13:25.571181-03	503	503 - (2025-10-27)-(Vale - Mina de Carajás)-(Plástico Maleável)-(1880)	1	[{"added": {}}]	22	1
913	2025-10-29 15:16:40.809922-03	504	504 - (2025-10-27)-(Geosol)-(Misto de Perigosos)-(430)	1	[{"added": {}}]	22	1
914	2025-10-29 15:19:14.000215-03	26	PTJ2973	1	[{"added": {}}]	26	1
915	2025-10-29 15:19:40.963619-03	505	505 - (2025-10-28)-(Vale - Mina de Carajás)-(Papelão)-(1960)	1	[{"added": {}}]	22	1
916	2025-10-29 15:21:39.453647-03	506	506 - (2025-10-28)-(Civil Master)-(Misto)-(1070)	1	[{"added": {}}]	22	1
917	2025-10-29 15:36:05.737806-03	507	507 - (2025-10-28)-(Cerâmica Carajás)-(Cavaco)-(20840)	1	[{"added": {}}]	22	1
918	2025-10-29 15:37:44.329927-03	508	508 - (2025-10-28)-(Condomínio Nova Vida)-(Misto)-(620)	1	[{"added": {}}]	22	1
919	2025-10-29 15:39:45.527771-03	509	509 - (2025-10-28)-(Litucera)-(Misto)-(15390)	1	[{"added": {}}]	22	1
920	2025-10-29 15:39:54.623672-03	509	509 - (2025-10-28)-(Litucera)-(Misto)-(15390)	2	[{"changed": {"fields": ["Motorista"]}}]	22	1
921	2025-10-29 16:05:35.021735-03	29	Hygo	1	[{"added": {}}]	20	1
922	2025-10-29 16:06:04.40874-03	27	MPY9F29	1	[{"added": {}}]	26	1
923	2025-10-29 16:06:37.520103-03	510	510 - (2025-10-29)-(IPC)-(Fardo de Plástico(PEAD))-(2780)	1	[{"added": {}}]	22	1
924	2025-10-29 16:46:11.480684-03	511	511 - (2025-10-29)-(Geominas)-(Madeira)-(430)	1	[{"added": {}}]	22	1
925	2025-10-29 16:48:15.141076-03	512	512 - (2025-10-29)-(PA PME Gabinete do Comando Geral)-(Misto)-(450)	1	[{"added": {}}]	22	1
926	2025-10-29 16:48:28.518191-03	512	512 - (2025-10-29)-(Geominas)-(Misto)-(450)	2	[{"changed": {"fields": ["Cliente"]}}]	22	1
927	2025-10-29 16:49:57.165503-03	513	513 - (2025-10-29)-(PA PME Gabinete do Comando Geral)-(Misto)-(180)	1	[{"added": {}}]	22	1
928	2025-10-29 16:52:34.971568-03	514	514 - (2025-10-29)-(Vale - Mina de Carajás)-(Papelão)-(2510)	1	[{"added": {}}]	22	1
929	2025-10-29 16:54:29.789038-03	515	515 - (2025-10-29)-(KGR - Pátio 2)-(Misto)-(1240)	1	[{"added": {}}]	22	1
930	2025-10-29 16:55:34.918172-03	516	516 - (2025-10-29)-(Vale - Mina de Carajás)-(Plástico Maleável)-(2450)	1	[{"added": {}}]	22	1
931	2025-10-31 08:26:50.662992-03	517	517 - (2025-10-29)-(KGR - Pátio 2)-(Sucata Metálica Ferrosa)-(3960)	1	[{"added": {}}]	22	1
932	2025-10-31 08:28:34.709651-03	518	518 - (2025-10-30)-(Friboi Frigorifico JBS)-(Cavaco)-(21140)	1	[{"added": {}}]	22	1
933	2025-10-31 08:31:19.935209-03	519	519 - (2025-10-30)-(Geosol)-(Misto)-(1860)	1	[{"added": {}}]	22	1
934	2025-10-31 08:32:21.586923-03	520	520 - (2025-10-30)-(Geosol)-(Misto de CSAO)-(72830)	1	[{"added": {}}]	22	1
935	2025-10-31 08:32:35.184093-03	520	520 - (2025-10-30)-(Geosol)-(Misto de CSAO)-(2830)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
936	2025-10-31 08:33:44.387113-03	521	521 - (2025-10-30)-(Armac)-(Madeira)-(390)	1	[{"added": {}}]	22	1
937	2025-10-31 08:34:50.117323-03	522	522 - (2025-10-30)-(Canopus Veículos)-(Misto)-(460)	1	[{"added": {}}]	22	1
938	2025-10-31 09:42:35.48985-03	523	523 - (2025-10-31)-(Litucera)-(Misto)-(14640)	1	[{"added": {}}]	22	1
939	2025-10-31 14:44:01.160837-03	524	524 - (2025-10-31)-(Partage Shopping)-(Papelão)-(2650)	1	[{"added": {}}]	22	1
940	2025-10-31 14:45:24.593309-03	525	525 - (2025-10-31)-(Sotreq - Parauapebas)-(Madeira)-(2370)	1	[{"added": {}}]	22	1
941	2025-10-31 15:00:14.927997-03	526	526 - (2025-10-31)-(Vale - Mina de Carajás)-(Plástico Maleável)-(1550)	1	[{"added": {}}]	22	1
942	2025-11-03 15:07:50.890122-03	527	527 - (2025-11-03)-(OZ - Antas Norte)-(Misto)-(13960)	1	[{"added": {}}]	22	1
943	2025-11-03 15:09:40.819995-03	528	528 - (2025-11-03)-(Vale - Mina de Carajás)-(Papelão)-(2100)	1	[{"added": {}}]	22	1
944	2025-11-05 16:10:40.244319-03	30	Daniel M. Cardoso	1	[{"added": {}}]	20	1
945	2025-11-05 16:10:45.821567-03	503	503 - (2025-10-27)-(Vale - Mina de Carajás)-(Plástico Maleável)-(1880)	2	[{"changed": {"fields": ["Motorista"]}}]	22	1
946	2025-11-05 16:14:23.280533-03	31	Cristiano R. Silva	1	[{"added": {}}]	20	1
947	2025-11-05 16:14:27.881003-03	505	505 - (2025-10-28)-(Vale - Mina de Carajás)-(Papelão)-(1960)	2	[{"changed": {"fields": ["Motorista"]}}]	22	1
948	2025-11-05 16:15:32.731367-03	514	514 - (2025-10-29)-(Vale - Mina de Carajás)-(Papelão)-(2510)	2	[{"changed": {"fields": ["Motorista"]}}]	22	1
949	2025-11-05 16:19:22.474546-03	516	516 - (2025-10-29)-(Vale - Mina de Carajás)-(Plástico Maleável)-(2450)	2	[{"changed": {"fields": ["Motorista"]}}]	22	1
950	2025-11-05 16:21:24.014807-03	526	526 - (2025-10-31)-(Vale - Mina de Carajás)-(Plástico Maleável)-(1550)	2	[{"changed": {"fields": ["Motorista"]}}]	22	1
951	2025-11-05 16:21:49.61091-03	528	528 - (2025-11-03)-(Vale - Mina de Carajás)-(Papelão)-(2100)	2	[{"changed": {"fields": ["Motorista"]}}]	22	1
952	2025-11-06 08:06:16.363781-03	527	527 - (2025-11-03)-(OZ - Antas Norte)-(Misto)-(740)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
953	2025-11-06 08:08:58.295883-03	31	Plástico Rígido	1	[{"added": {}}]	23	1
954	2025-11-06 08:09:19.67731-03	529	529 - (2025-11-03)-(Vale - Mina de Carajás)-(Plástico Rígido)-(2180)	1	[{"added": {}}]	22	1
955	2025-11-06 08:13:47.485227-03	530	530 - (2025-11-03)-(Geosol)-(Misto de Perigosos)-(730)	1	[{"added": {}}]	22	1
956	2025-11-06 08:19:43.631087-03	531	531 - (2025-11-03)-(Litucera)-(Misto)-(9680)	1	[{"added": {}}]	22	1
957	2025-11-06 08:25:26.414578-03	532	532 - (2025-11-04)-(Traterra)-(Misto de Perigosos)-(710)	1	[{"added": {}}]	22	1
958	2025-11-06 08:25:53.146433-03	532	532 - (2025-11-04)-(Traterra)-(Misto de Perigosos)-(340)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
959	2025-11-06 08:27:51.878719-03	533	533 - (2025-11-04)-(Condomínio Nova Vida)-(Misto)-(710)	1	[{"added": {}}]	22	1
960	2025-11-06 08:29:12.236384-03	534	534 - (2025-11-04)-(Plangecon)-(Misto de Perigosos)-(740)	1	[{"added": {}}]	22	1
961	2025-11-06 08:38:46.064421-03	59	Vale - Serra Leste	1	[{"added": {}}]	19	1
962	2025-11-06 08:39:31.222833-03	32	Francinaldo L. Silva	1	[{"added": {}}]	20	1
963	2025-11-06 08:40:03.280499-03	28	NWC5376	1	[{"added": {}}]	26	1
964	2025-11-06 08:41:41.309325-03	535	535 - (2025-11-04)-(Vale - Serra Leste)-(Papelão)-(2120)	1	[{"added": {}}]	22	1
965	2025-11-06 08:42:09.86909-03	528	528 - (2025-11-03)-(Vale - Mina de Carajás)-(Papelão)-(2100)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
966	2025-11-06 08:44:40.326881-03	536	536 - (2025-11-04)-(Vale - Mina de Carajás)-(Plástico Rígido)-(2190)	1	[{"added": {}}]	22	1
967	2025-11-06 08:45:13.541693-03	536	536 - (2025-11-04)-(Vale - Mina de Carajás)-(Plástico Rígido)-(1930)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
968	2025-11-06 08:45:27.367521-03	536	536 - (2025-11-05)-(Vale - Mina de Carajás)-(Plástico Rígido)-(1930)	2	[{"changed": {"fields": ["Data"]}}]	22	1
969	2025-11-06 08:47:00.598073-03	32	Big Bag	1	[{"added": {}}]	23	1
970	2025-11-06 08:47:28.058174-03	536	536 - (2025-11-05)-(Vale - Mina de Carajás)-(Big Bag)-(2140)	2	[{"changed": {"fields": ["Motorista", "Placa", "Res\\u00edduo", "Pb", "Tara", "Adi\\u00e7\\u00e3o"]}}]	22	1
971	2025-11-06 08:47:52.806619-03	536	536 - (2025-11-04)-(Vale - Mina de Carajás)-(Big Bag)-(2140)	2	[{"changed": {"fields": ["Data"]}}]	22	1
972	2025-11-06 08:51:26.682502-03	537	537 - (2025-11-04)-(Geosol)-(Misto de CSAO)-(790)	1	[{"added": {}}]	22	1
973	2025-11-06 08:53:46.841616-03	60	Virtu GNL - Parauapebas	1	[{"added": {}}]	19	1
974	2025-11-06 08:55:00.577616-03	538	538 - (2025-11-04)-(Virtu GNL - Parauapebas)-(Madeira)-(160)	1	[{"added": {}}]	22	1
975	2025-11-06 08:56:43.641066-03	539	539 - (2025-11-05)-(Vale - Mina de Carajás)-(Plástico Rígido)-(1930)	1	[{"added": {}}]	22	1
976	2025-11-06 08:58:03.20049-03	33	Wilson C. Amorim	1	[{"added": {}}]	20	1
977	2025-11-06 08:58:37.081439-03	29	RSF0G21	1	[{"added": {}}]	26	1
978	2025-11-06 08:59:08.642146-03	540	540 - (2025-11-05)-(Vale - Mina de Carajás)-(Plástico Rígido)-(2190)	1	[{"added": {}}]	22	1
979	2025-11-06 09:01:51.826637-03	541	541 - (2025-11-05)-(Armac)-(Misto)-(210)	1	[{"added": {}}]	22	1
980	2025-11-06 09:03:17.66399-03	542	542 - (2025-11-05)-(Vale - Mina de Carajás)-(Papelão)-(3300)	1	[{"added": {}}]	22	1
981	2025-11-06 09:04:55.769791-03	543	543 - (2025-11-05)-(Vale - Mina de Carajás)-(Papelão)-(3060)	1	[{"added": {}}]	22	1
982	2025-11-06 10:13:53.93213-03	544	544 - (2025-11-06)-(Rip - Escritório)-(Misto)-(350)	1	[{"added": {}}]	22	1
983	2025-11-06 10:14:32.819233-03	545	545 - (2025-11-06)-(Canopus Veículos)-(Misto)-(330)	1	[{"added": {}}]	22	1
984	2025-11-06 10:29:31.416834-03	546	546 - (2025-11-06)-(Friboi Frigorifico JBS)-(Cavaco)-(25120)	1	[{"added": {}}]	22	1
985	2025-11-07 10:49:05.039462-03	547	547 - (2025-11-07)-(Litucera)-(Misto)-(9490)	1	[{"added": {}}]	22	1
986	2025-11-07 10:56:54.65177-03	548	548 - (2025-11-07)-(Friboi Frigorifico JBS)-(Madeira)-(21600)	1	[{"added": {}}]	22	1
987	2025-11-07 11:36:25.990653-03	549	549 - (2025-11-07)-(Intertek)-(Misto)-(3760)	1	[{"added": {}}]	22	1
988	2025-11-10 14:55:11.268049-03	550	550 - (2025-11-07)-(Vale - Mina de Carajás)-(Plástico Rígido)-(1990)	1	[{"added": {}}]	22	1
989	2025-11-10 14:55:33.690161-03	550	550 - (2025-11-07)-(Vale - Mina de Carajás)-(Plástico Rígido)-(1730)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
990	2025-11-10 14:58:04.526476-03	551	551 - (2025-11-07)-(Vale - Mina de Carajás)-(Plástico Rígido)-(1990)	1	[{"added": {}}]	22	1
991	2025-11-10 14:59:02.765608-03	552	552 - (2025-11-07)-(Vale - Mina de Carajás)-(Plástico Rígido)-(1960)	1	[{"added": {}}]	22	1
992	2025-11-10 15:00:42.813516-03	553	553 - (2025-11-07)-(Aena)-(Misto)-(340)	1	[{"added": {}}]	22	1
993	2025-11-10 15:02:55.140788-03	554	554 - (2025-11-10)-(Vale - Mina de Carajás)-(Plástico Rígido)-(1930)	1	[{"added": {}}]	22	1
994	2025-11-10 15:05:15.004691-03	555	555 - (2025-11-10)-(Vale - Mina de Carajás)-(Plástico Rígido)-(1840)	1	[{"added": {}}]	22	1
995	2025-11-10 15:06:33.301255-03	556	556 - (2025-11-10)-(Friboi Frigorifico JBS)-(Cavaco)-(21940)	1	[{"added": {}}]	22	1
996	2025-11-10 15:09:23.06746-03	557	557 - (2025-11-10)-(Vale - Mina de Carajás)-(Papelão)-(21830)	1	[{"added": {}}]	22	1
997	2025-11-10 15:12:53.624658-03	557	557 - (2025-11-10)-(Vale - Mina de Carajás)-(Papelão)-(1670)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
998	2025-11-10 15:25:15.930433-03	34	Emilio Gempka	1	[{"added": {}}]	20	1
999	2025-11-10 15:27:31.246042-03	558	558 - (2025-11-10)-(Leopel)-(Papelão)-(None)	1	[{"added": {}}]	22	1
1000	2025-11-10 15:37:35.803199-03	559	559 - (2025-11-10)-(Vale - Mina de Carajás)-(Plástico Rígido)-(2140)	1	[{"added": {}}]	22	1
1001	2025-11-10 17:48:44.426463-03	553	553 - (2025-11-07)-(Aena)-(Misto)-(340)	2	[{"changed": {"fields": ["Os"]}}]	22	1
1002	2025-11-10 17:49:56.599369-03	356	356 - (2025-09-16)-(Aena)-(Misto)-(730)	2	[{"changed": {"fields": ["Motorista"]}}]	22	1
1003	2025-11-10 18:11:03.091251-03	558	558 - (2025-11-10)-(Leopel)-(Papelão)-(20580)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
1004	2025-11-10 18:17:01.541681-03	30	ATR2722	1	[{"added": {}}]	26	1
1005	2025-11-10 18:17:07.295056-03	558	558 - (2025-11-10)-(Leopel)-(Papelão)-(20580)	2	[{"changed": {"fields": ["Placa"]}}]	22	1
1006	2025-11-10 18:19:52.019749-03	558	558 - (2025-11-10)-(Leopel)-(Papelão)-(20580)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
1007	2025-11-11 14:10:32.810402-03	560	560 - (2025-11-11)-(Geosol)-(Misto de CSAO)-(2950)	1	[{"added": {}}]	22	1
1008	2025-11-11 14:11:35.201006-03	561	561 - (2025-11-11)-(Sotreq - Parauapebas)-(Madeira)-(16310)	1	[{"added": {}}]	22	1
1009	2025-11-11 14:18:15.426326-03	561	561 - (2025-11-11)-(Sotreq - Parauapebas)-(Madeira)-(2770)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1010	2025-11-11 16:21:35.449323-03	562	562 - (2025-11-11)-(Epiroc)-(Papelão)-(350)	1	[{"added": {}}]	22	1
1011	2025-11-11 16:23:16.982115-03	563	563 - (2025-11-11)-(Vale - Mina de Carajás)-(Papelão)-(1930)	1	[{"added": {}}]	22	1
1012	2025-11-12 09:22:35.098772-03	564	564 - (2025-11-12)-(Vale - Mina de Carajás)-(Plástico Rígido)-(1840)	1	[{"added": {}}]	22	1
1013	2025-11-12 09:25:41.787105-03	61	Prefeitura de Parauapebas	1	[{"added": {}}]	19	1
1014	2025-11-12 09:29:25.767929-03	565	565 - (2025-11-12)-(Prefeitura de Parauapebas)-(Misto)-(17620)	1	[{"added": {}}]	22	1
1015	2025-11-12 09:32:37.805412-03	61	Prefeitura de Parauapebas	2	[{"changed": {"fields": ["Cnpj"]}}]	19	1
1016	2025-11-12 09:41:38.712568-03	566	566 - (2025-11-11)-(OZ - Antas Norte)-(Misto)-(600)	1	[{"added": {}}]	22	1
1017	2025-11-12 09:42:33.936078-03	567	567 - (2025-11-11)-(Condomínio Nova Vida)-(Misto)-(790)	1	[{"added": {}}]	22	1
1018	2025-11-13 09:05:34.903425-03	565	565 - (2025-11-12)-(Prefeitura de Parauapebas)-(Misto)-(14040)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1019	2025-11-13 09:06:07.470402-03	565	565 - (2025-11-12)-(Prefeitura de Parauapebas)-(Misto)-(14040)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
1020	2025-11-13 09:08:20.02141-03	568	568 - (2025-11-12)-(VIX Ambiental)-(Misto de Perigosos)-(12730)	1	[{"added": {}}]	22	1
1021	2025-11-13 09:15:09.885177-03	569	569 - (2025-11-13)-(Vale - Mina de Carajás)-(Plástico Rígido)-(2640)	1	[{"added": {}}]	22	1
1022	2025-11-13 09:17:05.186171-03	570	570 - (2025-11-13)-(Vale - Mina de Carajás)-(Plástico Rígido)-(17120)	1	[{"added": {}}]	22	1
1023	2025-11-13 09:20:58.589497-03	31	RSF0G51	1	[{"added": {}}]	26	1
1024	2025-11-13 09:21:34.323098-03	571	571 - (2025-11-13)-(Vale - Mina de Carajás)-(Plástico Rígido)-(1530)	1	[{"added": {}}]	22	1
1025	2025-11-13 09:21:52.995889-03	570	570 - (2025-11-13)-(Vale - Mina de Carajás)-(Plástico Rígido)-(2120)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1026	2025-11-13 09:29:47.410306-03	572	572 - (2025-11-13)-(Vale - S11D)-(Misto)-(19020)	1	[{"added": {}}]	22	1
1027	2025-11-13 09:45:32.759448-03	572	572 - (2025-11-13)-(Vale - S11D)-(Misto)-(5520)	2	[{"changed": {"fields": ["Tara", "Adi\\u00e7\\u00e3o"]}}]	22	1
1028	2025-11-13 15:02:23.787819-03	573	573 - (2025-11-13)-(Vale - Mina de Carajás)-(Plástico Rígido)-(2020)	1	[{"added": {}}]	22	1
1029	2025-11-13 15:36:15.722967-03	35	Severino I. B. Santos	1	[{"added": {}}]	20	1
1030	2025-11-13 15:37:32.556535-03	32	DPC8B40	1	[{"added": {}}]	26	1
1031	2025-11-13 15:37:52.597933-03	574	574 - (2025-11-13)-(IPC)-(Plástico Maleável)-(None)	1	[{"added": {}}]	22	1
1032	2025-11-13 15:40:30.214213-03	575	575 - (2025-11-13)-(Vale - Mina de Carajás)-(Plástico Rígido)-(2810)	1	[{"added": {}}]	22	1
1033	2025-11-13 17:23:54.073768-03	576	576 - (2025-11-13)-(Partage Shopping)-(Papelão)-(14270)	1	[{"added": {}}]	22	1
1034	2025-11-13 17:52:13.308803-03	574	574 - (2025-11-13)-(IPC)-(Plástico Maleável)-(5110)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
1035	2025-11-13 18:07:18.61434-03	576	576 - (2025-11-13)-(Partage Shopping)-(Papelão)-(2640)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1036	2025-11-13 18:11:35.327668-03	577	577 - (2025-11-13)-(Sandvik)-(Madeira)-(13970)	1	[{"added": {}}]	22	1
1037	2025-11-13 18:12:12.267152-03	579	579 - (2025-11-13)-(Sandvik)-(Papelão)-(0)	1	[{"added": {}}]	22	1
1038	2025-11-13 18:13:39.319527-03	580	580 - (2025-11-13)-(OZ - Antas Norte)-(None)-(0)	1	[{"added": {}}]	22	1
1039	2025-11-13 18:33:44.844822-03	577	577 - (2025-11-13)-(Sandvik)-(Madeira)-(610)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1040	2025-11-13 18:34:06.851683-03	579	579 - (2025-11-13)-(Sandvik)-(Papelão)-(13360)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
1041	2025-11-13 18:35:05.493836-03	580	580 - (2025-11-13)-(OZ - Antas Norte)-(None)-(4720)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
1042	2025-11-13 18:35:14.228254-03	580	580 - (2025-11-13)-(OZ - Antas Norte)-(Misto de CSAO)-(4720)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
1043	2025-11-13 18:37:19.170136-03	581	581 - (2025-11-13)-(OZ - Antas Norte)-(Misto de Perigosos)-(7890)	1	[{"added": {}}]	22	1
1044	2025-11-13 18:42:28.638866-03	581	581 - (2025-11-13)-(OZ - Antas Norte)-(Misto de Perigosos)-(1170)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1045	2025-11-14 08:06:48.643641-03	576	576 - (2025-11-13)-(Partage Shopping)-(Papelão)-(2640)	2	[{"changed": {"fields": ["Os"]}}]	22	1
1046	2025-11-14 08:07:03.57331-03	577	577 - (2025-11-13)-(Sandvik)-(Madeira)-(610)	2	[{"changed": {"fields": ["Os"]}}]	22	1
1047	2025-11-14 08:07:13.490706-03	579	579 - (2025-11-13)-(Sandvik)-(Papelão)-(13360)	2	[{"changed": {"fields": ["Os"]}}]	22	1
1048	2025-11-14 08:07:35.119082-03	580	580 - (2025-11-13)-(OZ - Antas Norte)-(Misto de CSAO)-(4720)	2	[{"changed": {"fields": ["Os"]}}]	22	1
1049	2025-11-14 08:07:43.536917-03	581	581 - (2025-11-13)-(OZ - Antas Norte)-(Misto de Perigosos)-(1170)	2	[{"changed": {"fields": ["Os"]}}]	22	1
1050	2025-11-14 08:30:41.087233-03	582	582 - (2025-11-14)-(Friboi Frigorifico JBS)-(None)-(22780)	1	[{"added": {}}]	22	1
1051	2025-11-14 08:30:54.548768-03	582	582 - (2025-11-14)-(Friboi Frigorifico JBS)-(Cavaco)-(22780)	2	[{"changed": {"fields": ["Motorista", "Res\\u00edduo"]}}]	22	1
1052	2025-11-14 08:33:25.447537-03	579	579 - (2025-11-13)-(Sandvik)-(Papelão)-(350)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1053	2025-11-14 10:35:05.256505-03	36	Cleiton O. Silva	1	[{"added": {}}]	20	1
1054	2025-11-14 10:35:33.426755-03	33	OLY4G60	1	[{"added": {}}]	26	1
1055	2025-11-14 10:36:02.104501-03	583	583 - (2025-11-14)-(IPC)-(Fardo de Plástico(PS))-(1890)	1	[{"added": {}}]	22	1
1056	2025-11-14 10:36:39.311631-03	584	584 - (2025-11-14)-(IPC)-(Fardo de Plástico(Pet))-(-730)	1	[{"added": {}}]	22	1
1057	2025-11-14 10:36:51.090225-03	584	584 - (2025-11-14)-(IPC)-(Fardo de Plástico(Pet))-(730)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
1058	2025-11-14 16:23:40.918796-03	37	Olimpio F. Oliveira	1	[{"added": {}}]	20	1
1059	2025-11-14 16:23:46.346983-03	571	571 - (2025-11-13)-(Vale - Mina de Carajás)-(Plástico Rígido)-(1530)	2	[{"changed": {"fields": ["Motorista"]}}]	22	1
1060	2025-11-14 16:33:46.580657-03	585	585 - (2025-11-14)-(Vale - Mina de Carajás)-(Plástico Rígido)-(3860)	1	[{"added": {}}]	22	1
1061	2025-11-14 16:36:02.400495-03	38	Thiago N. Araujo	1	[{"added": {}}]	20	1
1062	2025-11-14 16:36:49.766389-03	34	PYO0C47	1	[{"added": {}}]	26	1
1063	2025-11-14 16:38:04.450463-03	586	586 - (2025-11-14)-(Vale - Mina de Carajás)-(Big Bag)-(3790)	1	[{"added": {}}]	22	1
1064	2025-11-14 16:45:48.684938-03	587	587 - (2025-11-14)-(Sandvik)-(Misto de Perigosos)-(2040)	1	[{"added": {}}]	22	1
1065	2025-11-14 16:47:35.20964-03	588	588 - (2025-11-14)-(Hidral Press)-(Misto de Perigosos)-(430)	1	[{"added": {}}]	22	1
1066	2025-11-14 16:47:55.517831-03	587	587 - (2025-11-14)-(Sandvik)-(Misto de Perigosos)-(2040)	2	[{"changed": {"fields": ["Os"]}}]	22	1
1067	2025-11-14 16:56:39.066382-03	589	589 - (2025-11-14)-(Vale - Mina de Carajás)-(Plástico Rígido)-(1570)	1	[{"added": {}}]	22	1
1068	2025-11-14 17:14:32.96143-03	590	590 - (2025-11-14)-(Vale - Mina de Carajás)-(Papelão)-(2240)	1	[{"added": {}}]	22	1
1069	2025-11-14 17:30:53.890345-03	591	591 - (2025-11-14)-(OZ - Pedra Branca)-(Misto de CSAO)-(17650)	1	[{"added": {}}]	22	1
1070	2025-11-17 08:33:35.071568-03	592	592 - (2025-11-17)-(Hidral Press)-(Misto)-(13060)	1	[{"added": {}}]	22	1
1071	2025-11-17 08:44:54.341002-03	592	592 - (2025-11-17)-(Hidral Press)-(Misto)-(340)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1072	2025-11-17 09:05:53.497943-03	593	593 - (2025-11-17)-(Canopus Veículos)-(Misto)-(360)	1	[{"added": {}}]	22	1
1073	2025-11-17 09:22:42.963807-03	593	593 - (2025-11-17)-(Canopus Veículos)-(Misto)-(100)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
1074	2025-11-17 09:56:33.927647-03	593	593 - (2025-11-17)-(Canopus Veículos)-(Misto)-(100)	2	[{"changed": {"fields": ["Os"]}}]	22	1
1075	2025-11-17 09:57:25.758183-03	594	594 - (2025-11-17)-(PA PME Gabinete do Comando Geral)-(Misto)-(12550)	1	[{"added": {}}]	22	1
1076	2025-11-17 09:59:51.470237-03	594	594 - (2025-11-17)-(PA PME Gabinete do Comando Geral)-(Misto)-(220)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1077	2025-11-17 11:41:17.58253-03	595	595 - (2025-11-17)-(Vale - S11D)-(Misto)-(500)	1	[{"added": {}}]	22	1
1078	2025-11-17 15:21:40.295872-03	596	596 - (2025-11-17)-(Vale - Salobo)-(Misto)-(370)	1	[{"added": {}}]	22	1
1079	2025-11-17 15:30:16.540784-03	597	597 - (2025-11-17)-(Litucera)-(Misto)-(13910)	1	[{"added": {}}]	22	1
1080	2025-11-17 15:35:11.045153-03	76	2025-11-17 - PEM4D23 - 13720 Kg	1	[{"added": {}}]	24	1
1081	2025-11-17 15:53:47.959673-03	597	597 - (2025-11-17)-(Litucera)-(Misto)-(13910)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
1082	2025-11-17 15:55:20.659205-03	77	2025-11-03 - RWT4E53 - 14070 Kg	1	[{"added": {}}]	24	1
1083	2025-11-17 15:55:30.59974-03	76	2025-11-17 - PEM4D23 - 13720 Kg	2	[{"changed": {"fields": ["Equipamentos"]}}]	24	1
1084	2025-11-17 16:08:04.411054-03	78	2025-09-12 - RWZ9B70 - 12980 Kg	1	[{"added": {}}]	24	1
1085	2025-11-17 16:13:14.005998-03	79	2025-09-04 - PEM4D23 - 13190 Kg	1	[{"added": {}}]	24	1
1086	2025-11-17 16:24:04.860047-03	80	2025-08-25 - RWZ9B70 - 13880 Kg	1	[{"added": {}}]	24	1
1087	2025-11-17 17:03:46.646-03	81	2025-08-19 - JBH0E45 - 13200 Kg	1	[{"added": {}}]	24	1
1088	2025-11-17 17:04:46.265921-03	82	2025-08-21 - PEM4D23 - 13230 Kg	1	[{"added": {}}]	24	1
1089	2025-11-17 17:08:40.718757-03	83	2025-08-27 - TVX4I75 - 16610 Kg	1	[{"added": {}}]	24	1
1090	2025-11-17 17:10:32.641804-03	84	2025-09-09 - RWT4E53 - 11790 Kg	1	[{"added": {}}]	24	1
1091	2025-11-17 17:13:17.065028-03	85	2025-09-26 - QVW5F45 - 13810 Kg	1	[{"added": {}}]	24	1
1092	2025-11-17 17:42:06.841637-03	598	598 - (2025-11-17)-(Vale - S11D)-(Misto)-(670)	1	[{"added": {}}]	22	1
1093	2025-11-17 17:42:55.871721-03	599	599 - (2025-11-17)-(Vale - S11D)-(Misto)-(450)	1	[{"added": {}}]	22	1
1094	2025-11-17 17:43:41.467849-03	600	600 - (2025-11-17)-(Vale - S11D)-(Misto)-(550)	1	[{"added": {}}]	22	1
1095	2025-11-17 17:45:28.296667-03	601	601 - (2025-11-17)-(Vale - S11D)-(Misto)-(620)	1	[{"added": {}}]	22	1
1096	2025-11-17 17:46:17.983666-03	602	602 - (2025-11-17)-(Vale - S11D)-(Misto)-(690)	1	[{"added": {}}]	22	1
1097	2025-11-17 18:03:39.770386-03	603	603 - (2025-11-17)-(Link's Manutenções de Equipamentos)-(Misto de Perigosos)-(240)	1	[{"added": {}}]	22	1
1098	2025-11-17 18:05:06.07279-03	604	604 - (2025-11-17)-(Tecnoloc)-(Misto de Perigosos)-(7660)	1	[{"added": {}}]	22	1
1099	2025-11-17 18:05:54.858744-03	605	605 - (2025-11-17)-(Esco)-(Misto de Perigosos)-(600)	1	[{"added": {}}]	22	1
1100	2025-11-17 18:14:32.053418-03	605	605 - (2025-11-17)-(Esco)-(Misto de CSAO)-(600)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
1101	2025-11-17 18:19:19.109783-03	604	604 - (2025-11-17)-(Tecnoloc)-(Misto de Perigosos)-(600)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1102	2025-11-18 10:46:30.583375-03	39	Frabricio S. Lima	1	[{"added": {}}]	20	1
1103	2025-11-18 10:47:02.514292-03	35	NVT6G81	1	[{"added": {}}]	26	1
1104	2025-11-18 10:47:32.34407-03	606	606 - (2025-11-18)-(Leopel)-(Papelão)-(None)	1	[{"added": {}}]	22	1
1105	2025-11-18 14:15:59.85227-03	607	607 - (2025-11-18)-(Plangecon)-(Plástico)-(90)	1	[{"added": {}}]	22	1
1106	2025-11-18 14:17:34.677719-03	608	608 - (2025-11-18)-(Rip - Galpão)-(Misto)-(360)	1	[{"added": {}}]	22	1
1107	2025-11-18 14:19:58.19613-03	609	609 - (2025-11-18)-(Condomínio Nova Vida)-(Misto)-(820)	1	[{"added": {}}]	22	1
1108	2025-11-18 14:56:58.988106-03	606	606 - (2025-11-18)-(Leopel)-(Papelão)-(16620)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
1109	2025-11-18 15:17:38.465098-03	39	Fabricio S. Lima	2	[{"changed": {"fields": ["Nome", "Abrevia\\u00e7\\u00e3o"]}}]	20	1
1110	2025-11-18 15:17:41.159841-03	606	606 - (2025-11-18)-(Leopel)-(Papelão)-(16620)	2	[]	22	1
1111	2025-11-18 15:21:14.375639-03	610	610 - (2025-11-18)-(Epiroc)-(Papelão)-(160)	1	[{"added": {}}]	22	1
1112	2025-11-18 16:36:44.274783-03	611	611 - (2025-11-18)-(Armac)-(Madeira)-(12400)	1	[{"added": {}}]	22	1
1113	2025-11-18 16:55:53.661185-03	611	611 - (2025-11-18)-(Armac)-(Madeira)-(110)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1114	2025-11-18 16:57:06.503551-03	62	Taipy Construções	1	[{"added": {}}]	19	1
1115	2025-11-18 16:58:57.003-03	612	612 - (2025-11-18)-(Taipy Construções)-(Misto)-(60)	1	[{"added": {}}]	22	1
1116	2025-11-18 17:01:09.268557-03	613	613 - (2025-11-18)-(Geosol)-(Misto de CSAO)-(10450)	1	[{"added": {}}]	22	1
1117	2025-11-18 17:28:34.821707-03	613	613 - (2025-11-18)-(Geosol)-(Misto de CSAO)-(3120)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1118	2025-11-18 17:31:46.970945-03	614	614 - (2025-11-18)-(Armac)-(Misto de Perigosos)-(7330)	1	[{"added": {}}]	22	1
1119	2025-11-18 17:38:16.820271-03	614	614 - (2025-11-18)-(Armac)-(Misto de Perigosos)-(350)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1120	2025-11-18 17:40:16.785953-03	615	615 - (2025-11-18)-(Armac)-(Misto)-(6980)	1	[{"added": {}}]	22	1
1121	2025-11-18 18:08:10.167864-03	615	615 - (2025-11-18)-(Armac)-(Misto)-(270)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1122	2025-11-18 18:08:20.713412-03	609	609 - (2025-11-18)-(Condomínio Nova Vida)-(Misto)-(820)	2	[{"changed": {"fields": ["Placa"]}}]	22	1
1123	2025-11-19 16:31:35.950499-03	616	616 - (2025-11-19)-(Sotreq - Parauapebas)-(Madeira)-(2570)	1	[{"added": {}}]	22	1
1124	2025-11-19 16:35:54.882945-03	617	617 - (2025-11-19)-(OZ - Pedra Branca)-(Misto)-(4380)	1	[{"added": {}}]	22	1
1125	2025-11-19 16:37:20.012927-03	618	618 - (2025-11-19)-(Vale - Mina de Carajás)-(Plástico Rígido)-(2180)	1	[{"added": {}}]	22	1
1126	2025-11-21 09:43:00.812925-03	619	619 - (2025-11-21)-(OZ - Pedra Branca)-(Misto de Perigosos)-(2110)	1	[{"added": {}}]	22	1
1127	2025-11-21 09:50:17.897208-03	620	620 - (2025-11-21)-(Litucera)-(Misto)-(8740)	1	[{"added": {}}]	22	1
1128	2025-11-21 10:02:13.937645-03	621	621 - (2025-11-21)-(Geominas)-(Madeira)-(137303)	1	[{"added": {}}]	22	1
1129	2025-11-21 10:02:44.110888-03	621	621 - (2025-11-21)-(Geominas)-(Madeira)-(13730)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
1130	2025-11-21 10:40:52.509741-03	622	622 - (2025-11-21)-(Vale - S11D)-(Misto)-(120)	1	[{"added": {}}]	22	1
1131	2025-11-21 10:41:41.989453-03	623	623 - (2025-11-21)-(Vale - S11D)-(Misto)-(150)	1	[{"added": {}}]	22	1
1132	2025-11-21 10:57:45.746191-03	624	624 - (2025-11-17)-(Vale - S11D)-(Misto)-(750)	1	[{"added": {}}]	22	1
1133	2025-11-21 11:09:14.652659-03	625	625 - (2025-11-21)-(Alterosa Pneus)-(Cavaco)-(19210)	1	[{"added": {}}]	22	1
1134	2025-11-21 11:12:26.447133-03	626	626 - (2025-11-21)-(Geominas)-(Misto)-(360)	1	[{"added": {}}]	22	1
1135	2025-11-21 11:16:40.024788-03	627	627 - (2025-11-21)-(Vale - S11D)-(Misto)-(170)	1	[{"added": {}}]	22	1
1136	2025-11-21 11:17:14.929595-03	628	628 - (2025-11-21)-(Vale - S11D)-(Misto)-(230)	1	[{"added": {}}]	22	1
1137	2025-11-21 11:17:54.330832-03	629	629 - (2025-11-21)-(Vale - S11D)-(Misto)-(360)	1	[{"added": {}}]	22	1
1138	2025-11-21 11:18:20.872416-03	630	630 - (2025-11-21)-(Vale - S11D)-(Misto)-(90)	1	[{"added": {}}]	22	1
1139	2025-11-21 11:22:12.447424-03	621	621 - (2025-11-21)-(Geominas)-(Madeira)-(330)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1140	2025-11-24 10:43:46.950149-03	631	631 - (2025-11-21)-(Geosol)-(Misto de Perigosos)-(810)	1	[{"added": {}}]	22	1
1141	2025-11-24 10:46:51.101005-03	632	632 - (2025-11-24)-(Canopus Veículos)-(Misto)-(150)	1	[{"added": {}}]	22	1
1142	2025-11-24 10:48:26.621595-03	633	633 - (2025-11-24)-(Traterra)-(Misto)-(360)	1	[{"added": {}}]	22	1
1143	2025-11-24 10:50:27.25815-03	634	634 - (2025-11-24)-(Prefeitura de Parauapebas)-(Misto)-(26310)	1	[{"added": {}}]	22	1
1144	2025-11-24 11:53:40.659671-03	635	635 - (2025-11-24)-(VIX Ambiental)-(Misto de Perigosos)-(16740)	1	[{"added": {}}]	22	1
1145	2025-11-24 11:54:27.773168-03	635	635 - (2025-11-24)-(VIX Ambiental)-(Misto de Perigosos)-(16740)	2	[{"changed": {"fields": ["Respons\\u00e1vel", "Adi\\u00e7\\u00e3o"]}}]	22	1
1146	2025-11-24 11:56:20.014374-03	86	2025-11-24 - PRZ3D34 - 13860 Kg	1	[{"added": {}}]	24	1
1147	2025-11-24 14:12:08.849822-03	634	634 - (2025-11-24)-(Prefeitura de Parauapebas)-(Misto)-(12000)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1148	2025-11-24 14:20:04.858429-03	86	2025-11-24 - PRZ3D34 - 13860 Kg	2	[{"changed": {"fields": ["Equipamentos"]}}]	24	1
1149	2025-11-24 14:20:22.331703-03	86	2025-11-24 - PRZ3D34 - 13860 Kg	2	[{"changed": {"fields": ["Equipamentos"]}}]	24	1
1150	2025-11-24 14:22:22.672739-03	635	635 - (2025-11-24)-(VIX Ambiental)-(Misto de Perigosos)-(16740)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
1151	2025-11-24 14:56:30.36188-03	636	636 - (2025-11-24)-(Geosol)-(Misto)-(11190)	1	[{"added": {}}]	22	1
1152	2025-11-24 15:04:36.54104-03	8	Ricardo L. Silva	2	[{"changed": {"fields": ["Ativo"]}}]	20	1
1153	2025-11-24 15:05:24.967683-03	637	637 - (2025-11-24)-(Tasa Lubrificantes)-(Óleo)-(None)	1	[{"added": {}}]	22	1
1154	2025-11-24 15:57:13.880301-03	636	636 - (2025-11-24)-(Geosol)-(Misto)-(1120)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1155	2025-11-24 16:16:34.156513-03	637	637 - (2025-11-24)-(Tasa Lubrificantes)-(Óleo)-(1410)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
1156	2025-11-24 17:58:40.39954-03	638	638 - (2025-11-24)-(FLSmidth)-(Madeira)-(440)	1	[{"added": {}}]	22	1
1157	2025-11-24 18:00:11.198007-03	639	639 - (2025-11-24)-(FLSmidth)-(Misto)-(280)	1	[{"added": {}}]	22	1
1158	2025-11-25 09:20:19.839583-03	36	PTJ6212	1	[{"added": {}}]	26	1
1159	2025-11-25 09:21:14.433919-03	640	640 - (2025-11-25)-(Vale - Mina de Carajás)-(Plástico Rígido)-(1990)	1	[{"added": {}}]	22	1
1160	2025-11-25 09:22:00.851329-03	641	641 - (2025-11-25)-(Vale - Mina de Carajás)-(Plástico Rígido)-(1650)	1	[{"added": {}}]	22	1
1161	2025-11-25 11:35:43.010487-03	642	642 - (2025-11-25)-(Condomínio Nova Vida)-(Misto)-(910)	1	[{"added": {}}]	22	1
1162	2025-11-25 14:22:12.262533-03	643	643 - (2025-11-25)-(Aena)-(Misto)-(370)	1	[{"added": {}}]	22	1
1163	2025-11-26 15:20:57.64518-03	644	644 - (2025-11-26)-(VIX Ambiental)-(Misto de Perigosos)-(15320)	1	[{"added": {}}]	22	1
1164	2025-11-26 15:22:45.985898-03	635	635 - (2025-11-24)-(VIX Ambiental)-(Misto de Perigosos)-(16740)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
1165	2025-11-26 15:47:55.457583-03	645	645 - (2025-11-25)-(Vale - Mina de Carajás)-(Plástico Rígido)-(1710)	1	[{"added": {}}]	22	1
1166	2025-11-26 15:50:56.505229-03	646	646 - (2025-11-25)-(Vale - Mina de Carajás)-(Plástico Rígido)-(2200)	1	[{"added": {}}]	22	1
1167	2025-11-26 15:52:07.37901-03	647	647 - (2025-11-25)-(Vale - Mina de Carajás)-(Plástico Maleável)-(1990)	1	[{"added": {}}]	22	1
1168	2025-11-26 15:53:49.651729-03	648	648 - (2025-11-25)-(CCBN)-(Misto)-(840)	1	[{"added": {}}]	22	1
1169	2025-11-27 08:53:26.482883-03	649	649 - (2025-11-26)-(Litucera)-(Misto)-(10230)	1	[{"added": {}}]	22	1
1170	2025-11-27 10:33:04.862604-03	650	650 - (2025-11-27)-(Sotreq - Parauapebas)-(Madeira)-(2070)	1	[{"added": {}}]	22	1
1171	2025-11-27 10:34:18.488716-03	651	651 - (2025-11-27)-(Plangecon)-(Misto de Perigosos)-(770)	1	[{"added": {}}]	22	1
1172	2025-11-27 10:36:56.973662-03	652	652 - (2025-11-27)-(Vale - Serra Leste)-(Papelão)-(26210)	1	[{"added": {}}]	22	1
1173	2025-11-27 11:01:37.097915-03	87	2025-11-27 - PRZ3D34 - 13750 Kg	1	[{"added": {}}]	24	1
1174	2025-11-27 14:47:19.428324-03	652	652 - (2025-11-27)-(Vale - Serra Leste)-(Papelão)-(3760)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1175	2025-11-27 14:51:23.225499-03	37	NWD7433	1	[{"added": {}}]	26	1
1176	2025-11-27 14:52:00.575383-03	653	653 - (2025-11-27)-(Vale - Mina de Carajás)-(Papelão)-(1960)	1	[{"added": {}}]	22	1
1177	2025-11-27 14:53:14.448839-03	654	654 - (2025-11-27)-(Partage Shopping)-(Papelão)-(2720)	1	[{"added": {}}]	22	1
1178	2025-11-27 14:53:58.691206-03	88	2025-11-27 - PRZ3D34 - 11910 Kg	1	[{"added": {}}]	24	1
1179	2025-11-27 14:57:47.396836-03	655	655 - (2025-11-27)-(Armac)-(Misto)-(200)	1	[{"added": {}}]	22	1
1180	2025-11-27 15:00:31.207286-03	656	656 - (2025-11-27)-(Auto Posto Vale Verde Filial)-(Misto de CSAO)-(1840)	1	[{"added": {}}]	22	1
1181	2025-11-27 15:01:43.299982-03	657	657 - (2025-11-27)-(Armac)-(Misto de Perigosos)-(250)	1	[{"added": {}}]	22	1
1182	2025-11-27 15:03:17.580224-03	658	658 - (2025-11-27)-(Hidral Press)-(Misto de Perigosos)-(270)	1	[{"added": {}}]	22	1
1183	2025-11-27 15:28:40.821401-03	659	659 - (2025-11-27)-(Canopus Veículos)-(Misto)-(120)	1	[{"added": {}}]	22	1
1184	2025-11-27 15:29:23.525574-03	660	660 - (2025-11-27)-(Vale - Mina de Carajás)-(Plástico Rígido)-(21720)	1	[{"added": {}}]	22	1
1185	2025-11-27 15:37:13.738329-03	660	660 - (2025-11-27)-(Vale - Mina de Carajás)-(Plástico Rígido)-(1720)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1186	2025-11-27 18:07:45.257006-03	661	661 - (2025-11-27)-(Ômega Service)-(Misto de Perigosos)-(710)	1	[{"added": {}}]	22	1
1187	2025-11-27 18:12:30.83872-03	63	VForte	1	[{"added": {}}]	19	1
1188	2025-11-27 18:13:12.153551-03	662	662 - (2025-11-27)-(VForte)-(Misto de Perigosos)-(130)	1	[{"added": {}}]	22	1
1189	2025-11-27 18:14:46.295715-03	663	663 - (2025-11-27)-(FLSmidth)-(Misto de Perigosos)-(8350)	1	[{"added": {}}]	22	1
1190	2025-11-27 18:26:33.901456-03	663	663 - (2025-11-27)-(FLSmidth)-(Misto de Perigosos)-(1600)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1191	2025-11-28 14:42:02.275407-03	38	ABT5F88	1	[{"added": {}}]	26	1
1192	2025-11-28 14:43:42.478602-03	40	Edson S. Moura	1	[{"added": {}}]	20	1
1193	2025-11-28 15:14:41.517897-03	664	664 - (2025-11-28)-(IPC)-(Plástico)-(None)	1	[{"added": {}}]	22	1
1194	2025-11-28 16:02:46.862573-03	665	665 - (2025-11-28)-(Esco)-(Madeira)-(760)	1	[{"added": {}}]	22	1
1195	2025-11-28 16:37:43.229661-03	664	664 - (2025-11-28)-(IPC)-(Plástico)-(3460)	2	[{"changed": {"fields": ["Pb", "Adi\\u00e7\\u00e3o"]}}]	22	1
1196	2025-11-28 16:41:49.230903-03	666	666 - (2025-11-28)-(IPC)-(Plástico)-(None)	1	[{"added": {}}]	22	1
1197	2025-11-28 17:03:44.589993-03	667	667 - (2025-11-28)-(Esco)-(Madeira)-(220)	1	[{"added": {}}]	22	1
1198	2025-11-28 17:27:02.59464-03	666	666 - (2025-11-28)-(IPC)-(Plástico)-(2530)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
1199	2025-12-01 08:47:46.782267-03	668	668 - (2025-12-01)-(Vale - Mina de Carajás)-(Plástico Maleável)-(1400)	1	[{"added": {}}]	22	1
1200	2025-12-01 08:58:47.089992-03	41	Emerson L. Simões	1	[{"added": {}}]	20	1
1201	2025-12-01 09:01:56.178274-03	33	Papele e Papelão	1	[{"added": {}}]	23	1
1202	2025-12-01 09:02:36.767198-03	33	Papel e Papelão	2	[{"changed": {"fields": ["Nome"]}}]	23	1
1203	2025-12-01 09:02:53.345173-03	669	669 - (2025-12-01)-(Vale - Mina de Carajás)-(Papel e Papelão)-(23700)	1	[{"added": {}}]	22	1
1204	2025-12-01 09:59:18.03523-03	669	669 - (2025-12-01)-(Vale - Mina de Carajás)-(Papel e Papelão)-(2250)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1205	2025-12-01 09:59:47.543652-03	669	669 - (2025-12-01)-(Vale - Mina de Carajás)-(Papel e Papelão)-(2250)	2	[{"changed": {"fields": ["Placa"]}}]	22	1
1206	2025-12-01 14:20:45.685287-03	670	670 - (2025-12-01)-(Vale - Mina de Carajás)-(Plástico Rígido)-(1490)	1	[{"added": {}}]	22	1
1207	2025-12-01 14:21:31.508256-03	671	671 - (2025-12-01)-(Partage Shopping)-(Misto)-(1490)	1	[{"added": {}}]	22	1
1208	2025-12-01 18:04:14.617982-03	672	672 - (2025-12-01)-(Geosol)-(Misto de CSAO)-(7720)	1	[{"added": {}}]	22	1
1209	2025-12-02 08:20:17.836408-03	672	672 - (2025-12-01)-(Geosol)-(Misto de CSAO)-(1130)	2	[{"changed": {"fields": ["Motorista", "Tara"]}}]	22	1
1210	2025-12-02 14:35:52.05192-03	673	673 - (2025-12-02)-(Vale - Mina de Carajás)-(Plástico Rígido)-(2380)	1	[{"added": {}}]	22	1
1211	2025-12-02 14:45:16.374979-03	674	674 - (2025-12-02)-(Vale - Mina de Carajás)-(Papel e Papelão)-(3100)	1	[{"added": {}}]	22	1
1212	2025-12-02 14:48:47.48544-03	674	674 - (2025-12-02)-(Vale - Mina de Carajás)-(Big Bag)-(3100)	2	[{"changed": {"fields": ["Res\\u00edduo", "Adi\\u00e7\\u00e3o"]}}]	22	1
1213	2025-12-02 14:55:17.190378-03	649	649 - (2025-11-26)-(Litucera)-(Misto)-(10230)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
1214	2025-12-02 15:05:48.304218-03	675	675 - (2025-12-02)-(Partage Shopping)-(Misto)-(990)	1	[{"added": {}}]	22	1
1215	2025-12-02 15:06:55.722225-03	676	676 - (2025-12-02)-(Litucera)-(Misto)-(11670)	1	[{"added": {}}]	22	1
1216	2025-12-02 15:13:35.034055-03	677	677 - (2025-12-02)-(Vale - Mina de Carajás)-(Papel e Papelão)-(2060)	1	[{"added": {}}]	22	1
1217	2025-12-02 15:17:11.338055-03	678	678 - (2025-12-02)-(Epiroc)-(Papelão)-(240)	1	[{"added": {}}]	22	1
1218	2025-12-02 15:19:01.666304-03	679	679 - (2025-12-02)-(Epiroc)-(Plástico)-(13640)	1	[{"added": {}}]	22	1
1219	2025-12-02 15:21:31.370984-03	675	675 - (2025-12-02)-(Partage Shopping)-(Orgânico)-(990)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
1220	2025-12-02 15:22:00.528558-03	676	676 - (2025-12-02)-(Litucera)-(Misto)-(11670)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
1221	2025-12-02 15:25:09.655907-03	676	676 - (2025-12-02)-(Litucera)-(Misto)-(11670)	2	[{"changed": {"fields": ["Entrada"]}}]	22	1
1222	2025-12-02 15:37:19.677973-03	679	679 - (2025-12-02)-(Epiroc)-(Plástico)-(320)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1223	2025-12-02 16:20:20.119584-03	680	680 - (2025-12-02)-(Epiroc)-(Papelão)-(12180)	1	[{"added": {}}]	22	1
1224	2025-12-02 17:46:58.95979-03	681	681 - (2025-12-02)-(Condomínio Nova Vida)-(Misto)-(810)	1	[{"added": {}}]	22	1
1225	2025-12-03 08:15:42.637405-03	682	682 - (2025-12-03)-(Vale - Serra Leste)-(Plástico Maleável)-(18190)	1	[{"added": {}}]	22	1
1226	2025-12-03 10:12:28.973708-03	682	682 - (2025-12-03)-(Vale - Serra Leste)-(Plástico Maleável)-(2050)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1227	2025-12-03 11:45:24.51874-03	683	683 - (2025-12-03)-(Taipy Construções)-(Misto)-(100)	1	[{"added": {}}]	22	1
1228	2025-12-03 11:46:56.460671-03	684	684 - (2025-12-03)-(Partage Shopping)-(Orgânico)-(1430)	1	[{"added": {}}]	22	1
1229	2025-12-03 11:48:11.973738-03	685	685 - (2025-12-03)-(Energisa)-(Madeira)-(230)	1	[{"added": {}}]	22	1
1230	2025-12-03 16:06:29.606724-03	686	686 - (2025-12-03)-(Vale - Mina de Carajás)-(Plástico Rígido)-(20200)	1	[{"added": {}}]	22	1
1231	2025-12-03 16:30:13.641197-03	687	687 - (2025-12-03)-(CCBN)-(Misto)-(530)	1	[{"added": {}}]	22	1
1232	2025-12-03 16:30:19.201918-03	687	687 - (2025-12-03)-(CCBN)-(Misto)-(530)	2	[{"changed": {"fields": ["Entrada"]}}]	22	1
1233	2025-12-03 16:35:17.887157-03	688	688 - (2025-12-03)-(CCBN)-(Madeira)-(13900)	1	[{"added": {}}]	22	1
1234	2025-12-03 16:35:34.142511-03	686	686 - (2025-12-03)-(Vale - Mina de Carajás)-(Plástico Rígido)-(2400)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1235	2025-12-04 10:13:36.557395-03	42	Gustavo C. Rocha	1	[{"added": {}}]	20	1
1236	2025-12-04 10:14:02.727197-03	39	NCM1G61	1	[{"added": {}}]	26	1
1237	2025-12-04 10:14:11.518723-03	39	NCM1F61	2	[{"changed": {"fields": ["Placa"]}}]	26	1
1238	2025-12-04 10:14:23.705997-03	689	689 - (2025-12-04)-(IPC)-(Plástico)-(None)	1	[{"added": {}}]	22	1
1239	2025-12-04 10:17:23.858315-03	690	690 - (2025-12-04)-(Canopus Veículos)-(Misto)-(210)	1	[{"added": {}}]	22	1
1240	2025-12-04 10:19:42.433784-03	691	691 - (2025-12-04)-(Partage Shopping)-(Orgânico)-(13230)	1	[{"added": {}}]	22	1
1241	2025-12-04 10:25:45.882743-03	689	689 - (2025-12-04)-(IPC)-(Plástico)-(6030)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
1242	2025-12-04 10:31:37.81658-03	691	691 - (2025-12-04)-(Partage Shopping)-(Orgânico)-(600)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1243	2025-12-04 14:57:33.236964-03	34	Pó de Varrição	1	[{"added": {}}]	23	1
1244	2025-12-04 14:57:58.723865-03	692	692 - (2025-12-04)-(Esco)-(Pó de Varrição)-(1920)	1	[{"added": {}}]	22	1
1245	2025-12-05 08:33:15.897475-03	693	693 - (2025-12-05)-(Civil Master)-(Misto)-(14290)	1	[{"added": {}}]	22	1
1246	2025-12-05 08:33:29.225039-03	693	693 - (2025-12-04)-(Civil Master)-(Misto)-(14290)	2	[{"changed": {"fields": ["Data"]}}]	22	1
1247	2025-12-05 15:30:30.375784-03	694	694 - (2025-12-05)-(Aena)-(Misto)-(5780)	1	[{"added": {}}]	22	1
1248	2025-12-05 15:31:12.294139-03	695	695 - (2025-12-05)-(Traterra)-(Misto de Perigosos)-(540)	1	[{"added": {}}]	22	1
1249	2025-12-05 15:57:44.715173-03	694	694 - (2025-12-05)-(Aena)-(Misto)-(620)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1250	2025-12-05 17:34:32.4918-03	696	696 - (2025-12-05)-(Partage Shopping)-(Orgânico)-(1120)	1	[{"added": {}}]	22	1
1251	2025-12-08 09:38:06.75799-03	697	697 - (2025-12-08)-(Vale - Mina de Carajás)-(Plástico Maleável)-(3410)	1	[{"added": {}}]	22	1
1252	2025-12-08 09:38:58.88213-03	698	698 - (2025-12-08)-(Vale - Mina de Carajás)-(Plástico Rígido)-(2410)	1	[{"added": {}}]	22	1
1253	2025-12-08 09:51:39.215334-03	43	Mateus S. Nascimento	1	[{"added": {}}]	20	1
1254	2025-12-08 09:52:10.187236-03	698	698 - (2025-12-08)-(Vale - Mina de Carajás)-(Plástico)-(2410)	2	[{"changed": {"fields": ["Motorista", "Res\\u00edduo", "Adi\\u00e7\\u00e3o"]}}]	22	1
1255	2025-12-08 14:30:01.092234-03	699	699 - (2025-12-08)-(Geosol)-(Misto de CSAO)-(2570)	1	[{"added": {}}]	22	1
1256	2025-12-09 09:16:58.435829-03	700	700 - (2025-12-08)-(Geosol)-(Misto de CSAO)-(8560)	1	[{"added": {}}]	22	1
1257	2025-12-09 09:19:58.816009-03	701	701 - (2025-12-08)-(Sotreq - Parauapebas)-(Madeira)-(1880)	1	[{"added": {}}]	22	1
1258	2025-12-09 09:21:14.535889-03	44	Carlos D. D. Gomes	1	[{"added": {}}]	20	1
1259	2025-12-09 09:23:16.099745-03	702	702 - (2025-12-08)-(Vale - Serra Leste)-(Plástico Rígido)-(3890)	1	[{"added": {}}]	22	1
1260	2025-12-09 16:48:02.453113-03	703	703 - (2025-12-09)-(Plangecon)-(Papelão)-(130)	1	[{"added": {}}]	22	1
1261	2025-12-09 16:48:40.992148-03	704	704 - (2025-12-09)-(Plangecon)-(Plástico)-(130)	1	[{"added": {}}]	22	1
1262	2025-12-09 16:50:38.718655-03	705	705 - (2025-12-09)-(Geosol)-(Misto de CSAO)-(5900)	1	[{"added": {}}]	22	1
1263	2025-12-09 16:51:29.29707-03	706	706 - (2025-12-09)-(Intertek)-(Misto)-(4890)	1	[{"added": {}}]	22	1
1264	2025-12-09 17:01:32.255353-03	707	707 - (2025-12-09)-(CKTR)-(Misto)-(13270)	1	[{"added": {}}]	22	1
1265	2025-12-09 17:16:02.276555-03	707	707 - (2025-12-09)-(CKTR)-(Misto)-(690)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1266	2025-12-10 09:35:16.641216-03	708	708 - (2025-12-10)-(Vale - Mina de Carajás)-(Plástico Rígido)-(4490)	1	[{"added": {}}]	22	1
1267	2025-12-10 09:37:58.530096-03	709	709 - (2025-12-10)-(Vale - Mina de Carajás)-(Plástico Rígido)-(1820)	1	[{"added": {}}]	22	1
1268	2025-12-10 10:19:14.987775-03	688	688 - (2025-12-03)-(CCBN)-(Madeira)-(1150)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1269	2025-12-10 15:08:26.423848-03	710	710 - (2025-12-10)-(Geosol)-(Misto de Perigosos)-(5390)	1	[{"added": {}}]	22	1
1270	2025-12-10 15:19:06.123807-03	710	710 - (2025-12-10)-(Geosol)-(Misto de Perigosos)-(280)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1271	2025-12-10 15:21:58.328457-03	710	710 - (2025-12-10)-(Geosol)-(Misto de Perigosos)-(280)	2	[{"changed": {"fields": ["Os"]}}]	22	1
1272	2025-12-11 08:24:08.70579-03	711	711 - (2025-12-10)-(Geosol)-(Misto de CSAO)-(2970)	1	[{"added": {}}]	22	1
1273	2025-12-11 09:44:53.786723-03	712	712 - (2025-12-11)-(Vale - Mina de Carajás)-(Big Bag)-(2080)	1	[{"added": {}}]	22	1
1274	2025-12-11 14:11:35.578628-03	713	713 - (2025-12-11)-(Condomínio Nova Vida)-(Misto)-(990)	1	[{"added": {}}]	22	1
1275	2025-12-11 14:45:48.898594-03	693	693 - (2025-12-04)-(Civil Master)-(Misto)-(870)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1276	2025-12-11 16:44:21.028449-03	714	714 - (2025-12-11)-(Tecnoloc)-(Misto de CSAO)-(7220)	1	[{"added": {}}]	22	1
1277	2025-12-11 16:45:20.282145-03	715	715 - (2025-12-11)-(Esco)-(Madeira)-(13850)	1	[{"added": {}}]	22	1
1278	2025-12-11 16:52:08.271677-03	716	716 - (2025-12-11)-(Geominas)-(Misto)-(6720)	1	[{"added": {}}]	22	1
1279	2025-12-11 17:06:41.665735-03	717	717 - (2025-12-11)-(Geominas)-(Plástico)-(6630)	1	[{"added": {}}]	22	1
1280	2025-12-11 17:07:25.88658-03	716	716 - (2025-12-11)-(Geominas)-(Misto)-(90)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1281	2025-12-11 17:13:07.992197-03	718	718 - (2025-12-11)-(Tecnoloc)-(Misto de Perigosos)-(5340)	1	[{"added": {}}]	22	1
1282	2025-12-11 17:13:23.939516-03	714	714 - (2025-12-11)-(Tecnoloc)-(Misto de CSAO)-(1880)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1283	2025-12-11 17:13:37.203743-03	715	715 - (2025-12-11)-(Esco)-(Madeira)-(690)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1284	2025-12-11 17:15:54.002304-03	717	717 - (2025-12-11)-(Geominas)-(Plástico)-(40)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1285	2025-12-11 17:26:09.491665-03	718	718 - (2025-12-11)-(Tecnoloc)-(Misto de Perigosos)-(330)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1286	2025-12-11 17:55:38.590841-03	719	719 - (2025-12-11)-(VIX Ambiental)-(Misto de Perigosos)-(14040)	1	[{"added": {}}]	22	1
1287	2025-12-12 09:49:07.769116-03	720	720 - (2025-12-12)-(Canopus Veículos)-(Misto)-(160)	1	[{"added": {}}]	22	1
1288	2025-12-12 09:50:26.495791-03	721	721 - (2025-12-12)-(Plangecon)-(Misto de Perigosos)-(5910)	1	[{"added": {}}]	22	1
1289	2025-12-12 10:05:17.467869-03	721	721 - (2025-12-12)-(Plangecon)-(Misto de Perigosos)-(790)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1290	2025-12-12 10:20:49.117234-03	722	722 - (2025-12-12)-(KGR - Pátio 2)-(Misto)-(1700)	1	[{"added": {}}]	22	1
1291	2025-12-12 11:06:01.239456-03	723	723 - (2025-12-12)-(KGR - Pátio 2)-(Misto)-(710)	1	[{"added": {}}]	22	1
1292	2025-12-12 14:25:29.396734-03	64	Major Drilling	1	[{"added": {}}]	19	1
1293	2025-12-12 14:26:24.284237-03	724	724 - (2025-12-12)-(Major Drilling)-(Misto de Perigosos)-(180)	1	[{"added": {}}]	22	1
1294	2025-12-12 14:27:43.551453-03	725	725 - (2025-12-12)-(Hidral Press)-(Misto de Perigosos)-(260)	1	[{"added": {}}]	22	1
1295	2025-12-12 14:57:32.952041-03	726	726 - (2025-12-12)-(KGR - Pátio 2)-(Sucata Eletrônica)-(16560)	1	[{"added": {}}]	22	1
1296	2025-12-12 15:04:14.072123-03	726	726 - (2025-12-12)-(KGR - Pátio 2)-(Sucata Eletrônica)-(3430)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1297	2025-12-12 16:34:30.430307-03	727	727 - (2025-12-12)-(Sandvik)-(Madeira)-(13840)	1	[{"added": {}}]	22	1
1298	2025-12-12 16:56:49.554201-03	727	727 - (2025-12-12)-(Sandvik)-(Madeira)-(390)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1299	2025-12-12 16:57:27.696259-03	728	728 - (2025-12-12)-(Sandvik)-(Papelão)-(370)	1	[{"added": {}}]	22	1
1300	2025-12-15 09:26:24.297432-03	35	Sucata de Cobre	1	[{"added": {}}]	23	1
1301	2025-12-15 09:26:50.073558-03	729	729 - (2025-12-15)-(Sotreq - Parauapebas)-(Sucata de Cobre)-(1630)	1	[{"added": {}}]	22	1
1302	2025-12-15 15:43:50.334942-03	730	730 - (2025-12-15)-(Vale - Mina de Carajás)-(Plástico)-(1700)	1	[{"added": {}}]	22	1
1303	2025-12-15 15:47:46.433224-03	731	731 - (2025-12-15)-(Rip - Galpão)-(Misto)-(690)	1	[{"added": {}}]	22	1
1304	2025-12-16 08:50:32.76053-03	732	732 - (2025-12-15)-(Epiroc)-(Madeira)-(490)	1	[{"added": {}}]	22	1
1305	2025-12-16 08:51:16.172179-03	733	733 - (2025-12-15)-(Epiroc)-(Papelão)-(370)	1	[{"added": {}}]	22	1
1306	2025-12-16 08:52:38.869746-03	734	734 - (2025-12-16)-(Virtu GNL - Parauapebas)-(Papelão)-(50)	1	[{"added": {}}]	22	1
1307	2025-12-16 08:54:34.061872-03	735	735 - (2025-12-16)-(Virtu GNL - Parauapebas)-(Plástico)-(50)	1	[{"added": {}}]	22	1
1308	2025-12-16 08:54:52.102703-03	735	735 - (2025-12-16)-(Virtu GNL - Parauapebas)-(Plástico)-(70)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
1309	2025-12-16 08:56:14.889938-03	736	736 - (2025-12-16)-(Virtu GNL - Parauapebas)-(Misto)-(50)	1	[{"added": {}}]	22	1
1310	2025-12-16 08:58:18.090325-03	737	737 - (2025-12-16)-(Virtu GNL - Parauapebas)-(Orgânico)-(5070)	1	[{"added": {}}]	22	1
1311	2025-12-16 09:02:24.580291-03	737	737 - (2025-12-16)-(Virtu GNL - Parauapebas)-(Orgânico)-(110)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1312	2025-12-16 09:03:08.71082-03	738	738 - (2025-12-16)-(Virtu GNL - Parauapebas)-(Sucata Metálica Ferrosa)-(4960)	1	[{"added": {}}]	22	1
1313	2025-12-16 09:05:48.367141-03	45	Adilson M. Silva	1	[{"added": {}}]	20	1
1314	2025-12-16 09:06:22.25986-03	40	RKX0J35	1	[{"added": {}}]	26	1
1315	2025-12-16 09:07:18.888653-03	739	739 - (2025-12-16)-(IPC)-(Papelão)-(None)	1	[{"added": {}}]	22	1
1316	2025-12-16 09:09:07.344666-03	41	HWY4B60	1	[{"added": {}}]	26	1
1317	2025-12-16 09:09:34.892475-03	740	740 - (2025-12-16)-(IPC)-(Plástico)-(None)	1	[{"added": {}}]	22	1
1318	2025-12-16 09:30:52.629641-03	739	739 - (2025-12-16)-(Leopel)-(Papelão)-(None)	2	[{"changed": {"fields": ["Cliente"]}}]	22	1
1319	2025-12-16 09:54:32.443031-03	741	741 - (2025-12-16)-(Litucera)-(Misto)-(23480)	1	[{"added": {}}]	22	1
1320	2025-12-16 10:06:01.093982-03	740	740 - (2025-12-16)-(IPC)-(Plástico)-(4650)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
1321	2025-12-16 10:18:48.545165-03	741	741 - (2025-12-16)-(Litucera)-(Misto)-(9520)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1322	2025-12-16 10:36:22.47758-03	742	742 - (2025-12-15)-(Vale - Mina de Carajás)-(Papelão)-(1170)	1	[{"added": {}}]	22	1
1323	2025-12-16 10:40:08.321425-03	742	742 - (2025-12-15)-(Vale - Mina de Carajás)-(Plástico Rígido)-(1170)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
1324	2025-12-16 10:42:12.074874-03	743	743 - (2025-12-15)-(Vale - Mina de Carajás)-(Papelão)-(1420)	1	[{"added": {}}]	22	1
1325	2025-12-16 10:43:31.84222-03	743	743 - (2025-12-15)-(Vale - Mina de Carajás)-(Plástico Rígido)-(1420)	2	[{"changed": {"fields": ["Res\\u00edduo", "Adi\\u00e7\\u00e3o"]}}]	22	1
1326	2025-12-16 10:44:01.083945-03	730	730 - (2025-12-15)-(Vale - Mina de Carajás)-(Papelão)-(1700)	2	[{"changed": {"fields": ["Res\\u00edduo", "Adi\\u00e7\\u00e3o"]}}]	22	1
1327	2025-12-16 10:48:38.953653-03	731	731 - (2025-12-15)-(Rip - Escritório)-(Misto)-(690)	2	[{"changed": {"fields": ["Cliente"]}}]	22	1
1328	2025-12-16 15:57:27.44595-03	739	739 - (2025-12-16)-(Leopel)-(Papelão)-(25650)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
1329	2025-12-16 17:44:21.194391-03	744	744 - (2025-12-16)-(Vale - Salobo)-(Madeira)-(16270)	1	[{"added": {}}]	22	1
1330	2025-12-16 17:50:30.857461-03	744	744 - (2025-12-16)-(Vale - Salobo)-(Madeira)-(2640)	2	[{"changed": {"fields": ["Tara", "Adi\\u00e7\\u00e3o"]}}]	22	1
1331	2025-12-17 08:58:00.99076-03	745	745 - (2025-12-16)-(Vale - Mina de Carajás)-(Papelão)-(2420)	1	[{"added": {}}]	22	1
1332	2025-12-17 09:01:15.006461-03	746	746 - (2025-12-16)-(Partage Shopping)-(Papelão)-(3070)	1	[{"added": {}}]	22	1
1333	2025-12-17 09:07:06.359785-03	747	747 - (2025-12-15)-(Sotreq - Canaã)-(Misto)-(850)	1	[{"added": {}}]	22	1
1334	2025-12-17 09:11:48.45892-03	748	748 - (2025-12-15)-(Sotreq - Canaã)-(Papelão)-(380)	1	[{"added": {}}]	22	1
1335	2025-12-17 09:14:33.391032-03	749	749 - (2025-12-16)-(Sotreq - Canaã)-(Papelão)-(240)	1	[{"added": {}}]	22	1
1336	2025-12-17 09:19:42.80309-03	750	750 - (2025-12-16)-(Sotreq - Canaã)-(Plástico)-(100)	1	[{"added": {}}]	22	1
1337	2025-12-17 09:21:23.732215-03	751	751 - (2025-12-16)-(Sotreq - Canaã)-(Sucata Metálica Ferrosa)-(160)	1	[{"added": {}}]	22	1
1338	2025-12-17 09:22:47.808538-03	752	752 - (2025-12-16)-(Sotreq - Canaã)-(Misto)-(80)	1	[{"added": {}}]	22	1
1339	2025-12-17 09:23:30.120435-03	753	753 - (2025-12-16)-(Sotreq - Canaã)-(Borracha Industrial)-(240)	1	[{"added": {}}]	22	1
1340	2025-12-17 09:24:15.767512-03	754	754 - (2025-12-16)-(Sotreq - Canaã)-(Madeira)-(520)	1	[{"added": {}}]	22	1
1341	2025-12-17 09:27:02.620606-03	755	755 - (2025-12-16)-(Condomínio Nova Vida)-(Misto)-(530)	1	[{"added": {}}]	22	1
1342	2025-12-17 09:28:36.410656-03	756	756 - (2025-12-16)-(Sotreq - Parauapebas)-(Madeira)-(2480)	1	[{"added": {}}]	22	1
1343	2025-12-17 09:32:11.640884-03	757	757 - (2025-12-16)-(Vale - Mina de Carajás)-(Papelão)-(3030)	1	[{"added": {}}]	22	1
1344	2025-12-17 09:34:19.910636-03	758	758 - (2025-12-16)-(Sandvik)-(Misto de Perigosos)-(1940)	1	[{"added": {}}]	22	1
1345	2025-12-17 09:35:38.869752-03	759	759 - (2025-12-17)-(Vale - Mina de Carajás)-(Plástico Rígido)-(1660)	1	[{"added": {}}]	22	1
1346	2025-12-17 10:42:53.13048-03	760	760 - (2025-12-17)-(Geosol)-(Misto de CSAO)-(None)	1	[{"added": {}}]	22	1
1347	2025-12-17 11:25:18.70445-03	760	760 - (2025-12-17)-(Geosol)-(Misto de CSAO)-(2670)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
1348	2025-12-17 11:48:19.361955-03	761	761 - (2025-12-17)-(Geosol)-(Misto de Perigosos)-(450)	1	[{"added": {}}]	22	1
1349	2025-12-17 11:48:24.874757-03	761	761 - (2025-12-17)-(Geosol)-(Misto de Perigosos)-(450)	2	[{"changed": {"fields": ["Os"]}}]	22	1
1350	2025-12-17 11:49:42.262594-03	760	760 - (2025-12-17)-(Geosol)-(Misto de CSAO)-(2590)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1351	2025-12-17 16:31:29.416485-03	762	762 - (2025-12-17)-(Geosol)-(Misto)-(810)	1	[{"added": {}}]	22	1
1352	2025-12-17 16:33:45.934126-03	763	763 - (2025-12-17)-(Litucera)-(Misto)-(11350)	1	[{"added": {}}]	22	1
1353	2025-12-17 16:34:30.346125-03	763	763 - (2025-12-17)-(Litucera)-(Misto)-(11350)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
1354	2025-12-17 17:27:22.645332-03	764	764 - (2025-12-17)-(Geominas)-(Misto de Perigosos)-(80)	1	[{"added": {}}]	22	1
1355	2025-12-17 17:28:08.296116-03	765	765 - (2025-12-17)-(Geominas)-(Plástico)-(30)	1	[{"added": {}}]	22	1
1356	2025-12-17 17:28:51.751312-03	766	766 - (2025-12-17)-(Geominas)-(Misto)-(130)	1	[{"added": {}}]	22	1
1357	2025-12-17 17:29:33.309584-03	767	767 - (2025-12-17)-(Geominas)-(Papelão)-(180)	1	[{"added": {}}]	22	1
1358	2025-12-17 17:29:58.837294-03	767	767 - (2025-12-17)-(Geominas)-(Orgânico)-(90)	2	[{"changed": {"fields": ["Res\\u00edduo", "Pb", "Tara"]}}]	22	1
1359	2025-12-17 17:31:52.264109-03	768	768 - (2025-12-17)-(FLSmidth)-(Papelão)-(180)	1	[{"added": {}}]	22	1
1360	2025-12-17 17:32:27.781393-03	769	769 - (2025-12-17)-(FLSmidth)-(Misto)-(240)	1	[{"added": {}}]	22	1
1361	2025-12-18 14:35:28.026453-03	770	770 - (2025-12-18)-(Vale - Mina de Carajás)-(Plástico Rígido)-(1620)	1	[{"added": {}}]	22	1
1362	2025-12-18 14:36:24.703135-03	771	771 - (2025-12-18)-(Aena)-(Misto)-(760)	1	[{"added": {}}]	22	1
1363	2025-12-18 18:23:27.667463-03	772	772 - (2025-12-18)-(CCBN)-(Misto)-(16330)	1	[{"added": {}}]	22	1
1364	2025-12-19 09:54:44.350797-03	772	772 - (2025-12-18)-(CCBN)-(Misto)-(2080)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1365	2025-12-19 10:02:59.804394-03	774	774 - (2025-12-19)-(CCBN)-(Madeira)-(1)	1	[{"added": {}}]	22	1
1366	2025-12-19 10:29:23.770374-03	774	774 - (2025-12-19)-(CCBN)-(Madeira)-(1370)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
1367	2025-12-19 14:18:40.058351-03	775	775 - (2025-12-19)-(Esco)-(RCC)-(4230)	1	[{"added": {}}]	22	1
1368	2025-12-19 14:19:33.857674-03	776	776 - (2025-12-19)-(Esco)-(Madeira)-(230)	1	[{"added": {}}]	22	1
1369	2025-12-19 15:07:50.145945-03	777	777 - (2025-12-19)-(Traterra)-(Misto)-(420)	1	[{"added": {}}]	22	1
1370	2025-12-19 15:09:04.925118-03	778	778 - (2025-12-19)-(Geominas)-(Madeira)-(630)	1	[{"added": {}}]	22	1
1371	2025-12-19 15:11:24.821095-03	779	779 - (2025-12-19)-(Geominas)-(Misto)-(14630)	1	[{"added": {}}]	22	1
1372	2025-12-19 15:24:22.073092-03	779	779 - (2025-12-19)-(Geominas)-(Misto)-(1780)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1373	2025-12-19 16:52:20.854402-03	780	780 - (2025-12-19)-(Canopus Veículos)-(Misto)-(12520)	1	[{"added": {}}]	22	1
1374	2025-12-19 16:54:30.102821-03	780	780 - (2025-12-19)-(Canopus Veículos)-(Misto)-(70)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1375	2025-12-22 08:41:49.054874-03	781	781 - (2025-12-22)-(Litucera)-(Misto)-(10240)	1	[{"added": {}}]	22	1
1376	2025-12-22 14:15:30.479187-03	782	782 - (2025-12-22)-(PA PME Gabinete do Comando Geral)-(Misto)-(460)	1	[{"added": {}}]	22	1
1377	2025-12-22 14:16:59.985992-03	783	783 - (2025-12-22)-(Epiroc)-(Plástico)-(13090)	1	[{"added": {}}]	22	1
1378	2025-12-22 15:31:10.64902-03	783	783 - (2025-12-22)-(Epiroc)-(Plástico)-(140)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1379	2025-12-23 10:55:36.763553-03	784	784 - (2025-12-23)-(Condomínio Nova Vida)-(Misto)-(910)	1	[{"added": {}}]	22	1
1380	2025-12-29 14:17:47.828751-03	785	785 - (2025-12-23)-(Vale - Mina de Carajás)-(Big Bag)-(2120)	1	[{"added": {}}]	22	1
1381	2025-12-29 14:19:02.38389-03	786	786 - (2025-12-23)-(Vale - Mina de Carajás)-(Plástico Rígido)-(1970)	1	[{"added": {}}]	22	1
1382	2025-12-29 14:25:09.776485-03	65	Cindertech	1	[{"added": {}}]	19	1
1383	2025-12-29 14:25:46.879653-03	787	787 - (2025-12-24)-(Cindertech)-(Misto)-(180)	1	[{"added": {}}]	22	1
1384	2025-12-29 14:25:50.569521-03	787	787 - (2025-12-24)-(Cindertech)-(Misto)-(180)	2	[{"changed": {"fields": ["Entrada"]}}]	22	1
1385	2025-12-29 14:28:05.702994-03	788	788 - (2025-12-29)-(Hidral Press)-(Misto)-(490)	1	[{"added": {}}]	22	1
1386	2025-12-29 14:48:28.480585-03	789	789 - (2025-12-29)-(Partage Shopping)-(Papelão)-(14810)	1	[{"added": {}}]	22	1
1387	2025-12-29 15:08:53.30744-03	789	789 - (2025-12-29)-(Partage Shopping)-(Papelão)-(2950)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1388	2025-12-29 15:34:15.681764-03	790	790 - (2025-12-29)-(Vale - Mina de Carajás)-(Plástico Rígido)-(1550)	1	[{"added": {}}]	22	1
1389	2025-12-29 15:50:41.223527-03	791	791 - (2025-12-29)-(Rip - Galpão)-(Misto)-(510)	1	[{"added": {}}]	22	1
1390	2025-12-29 16:50:27.624723-03	792	792 - (2025-12-29)-(Prefeitura de Parauapebas)-(Misto)-(17900)	1	[{"added": {}}]	22	1
1391	2025-12-29 16:52:28.342754-03	793	793 - (2025-12-29)-(Sotreq - Parauapebas)-(Madeira)-(2740)	1	[{"added": {}}]	22	1
1392	2025-12-29 17:06:00.112485-03	46	Wendol L. B. Santos	1	[{"added": {}}]	20	1
1393	2025-12-29 17:06:03.084473-03	792	792 - (2025-12-29)-(Prefeitura de Parauapebas)-(Misto)-(17900)	2	[{"changed": {"fields": ["Motorista"]}}]	22	1
1394	2025-12-29 18:05:14.852819-03	794	794 - (2025-12-29)-(VIX Ambiental)-(Misto de Perigosos)-(11960)	1	[{"added": {}}]	22	1
1395	2025-12-29 18:08:11.014939-03	794	794 - (2025-12-29)-(VIX Ambiental)-(Misto de Perigosos)-(11960)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
1396	2025-12-30 14:05:24.080104-03	795	795 - (2025-12-30)-(OZ - Antas Norte)-(Misto)-(14100)	1	[{"added": {}}]	22	1
1397	2025-12-30 14:08:52.551288-03	796	796 - (2025-12-30)-(Condomínio Nova Vida)-(Misto)-(640)	1	[{"added": {}}]	22	1
1398	2025-12-30 14:10:32.213526-03	797	797 - (2025-12-30)-(Vale - Mina de Carajás)-(Plástico)-(3160)	1	[{"added": {}}]	22	1
1399	2025-12-30 14:11:43.046836-03	798	798 - (2025-12-30)-(Armac)-(Misto de Perigosos)-(820)	1	[{"added": {}}]	22	1
1400	2025-12-30 14:13:51.56874-03	799	799 - (2025-12-30)-(Armac)-(Misto)-(330)	1	[{"added": {}}]	22	1
1401	2025-12-31 08:24:17.365242-03	800	800 - (2025-12-30)-(Vale - Mina de Carajás)-(Papelão)-(2250)	1	[{"added": {}}]	22	1
1402	2025-12-31 08:27:46.723074-03	801	801 - (2025-12-30)-(Vale - Mina de Carajás)-(Papelão)-(3670)	1	[{"added": {}}]	22	1
1403	2025-12-31 08:30:27.912763-03	802	802 - (2025-12-30)-(Reciclel Borrachas)-(Plástico)-(2070)	1	[{"added": {}}]	22	1
1404	2025-12-31 08:30:42.633614-03	802	802 - (2025-12-30)-(Vale - Serra Leste)-(Plástico)-(2070)	2	[{"changed": {"fields": ["Cliente"]}}]	22	1
1405	2025-12-31 08:39:31.717367-03	803	803 - (2025-12-31)-(Litucera)-(Misto)-(10720)	1	[{"added": {}}]	22	1
1406	2025-12-31 09:35:20.451751-03	803	803 - (2025-12-31)-(Litucera)-(Misto)-(12760)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
1407	2025-12-31 09:55:34.397613-03	804	804 - (2025-12-31)-(Canopus Veículos)-(Misto)-(230)	1	[{"added": {}}]	22	1
1408	2026-01-05 11:57:40.245319-03	805	805 - (2026-01-05)-(Aena)-(Misto)-(670)	1	[{"added": {}}]	22	1
1409	2026-01-05 15:30:38.058464-03	635	635 - (2025-11-24)-(VIX Ambiental)-(Misto de Perigosos)-(16740)	3		22	1
1410	2026-01-05 15:30:38.058552-03	146	146 - (2025-07-28)-(VIX Ambiental)-(Misto de Perigosos)-(17090)	3		22	1
1411	2026-01-05 15:30:38.058589-03	91	91 - (2025-07-09)-(VIX Ambiental)-(Misto de Perigosos)-(11470)	3		22	1
1412	2026-01-05 16:16:50.667919-03	806	806 - (2026-01-05)-(KGR - Base Matriz)-(Sucata Metálica Ferrosa)-(1460)	1	[{"added": {}}]	22	1
1413	2026-01-05 16:21:52.429555-03	807	807 - (2026-01-05)-(Vale - Mina de Carajás)-(Papel e Papelão)-(2230)	1	[{"added": {}}]	22	1
1414	2026-01-06 09:05:34.671977-03	808	808 - (2026-01-06)-(Vale - Mina de Carajás)-(Plástico Rígido)-(1420)	1	[{"added": {}}]	22	1
1415	2026-01-06 09:14:33.504381-03	809	809 - (2026-01-06)-(IPC)-(Plástico)-(1870)	1	[{"added": {}}]	22	1
1416	2026-01-06 09:16:18.49021-03	810	810 - (2026-01-06)-(IPC)-(Plástico)-(None)	1	[{"added": {}}]	22	1
1417	2026-01-06 10:56:55.797342-03	810	810 - (2026-01-06)-(IPC)-(Plástico)-(4090)	2	[{"changed": {"fields": ["Pb", "Adi\\u00e7\\u00e3o"]}}]	22	1
1418	2026-01-06 10:57:44.735701-03	811	811 - (2026-01-06)-(IPC)-(Plástico)-(680)	1	[{"added": {}}]	22	1
1419	2026-01-06 11:41:52.403631-03	812	812 - (2026-01-06)-(Plangecon)-(Papelão)-(100)	1	[{"added": {}}]	22	1
1420	2026-01-06 11:43:04.084361-03	813	813 - (2026-01-06)-(Plangecon)-(Plástico)-(100)	1	[{"added": {}}]	22	1
1421	2026-01-06 11:43:23.83115-03	812	812 - (2026-01-06)-(Plangecon)-(Papelão)-(80)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
1422	2026-01-06 14:09:15.284878-03	814	814 - (2026-01-06)-(IPC)-(Plástico)-(1420)	1	[{"added": {}}]	22	1
1423	2026-01-06 14:20:54.056545-03	815	815 - (2026-01-06)-(Vale - Mina de Carajás)-(Plástico)-(2280)	1	[{"added": {}}]	22	1
1424	2026-01-06 14:23:59.485273-03	815	815 - (2026-01-06)-(Vale - Mina de Carajás)-(Plástico)-(2280)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
1425	2026-01-06 16:44:02.291215-03	816	816 - (2026-01-06)-(Intertek)-(Misto)-(3370)	1	[{"added": {}}]	22	1
1426	2026-01-06 16:51:13.250147-03	817	817 - (2026-01-06)-(Condomínio Nova Vida)-(Misto)-(14020)	1	[{"added": {}}]	22	1
1427	2026-01-06 16:53:45.427252-03	817	817 - (2026-01-06)-(Condomínio Nova Vida)-(Misto)-(950)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1428	2026-01-06 17:40:36.691853-03	818	818 - (2026-01-06)-(Ômega Service)-(Misto de Perigosos)-(940)	1	[{"added": {}}]	22	1
1429	2026-01-07 08:18:39.387202-03	819	819 - (2026-01-06)-(Ômega Service)-(Misto)-(90)	1	[{"added": {}}]	22	1
1430	2026-01-07 08:19:24.317522-03	820	820 - (2026-01-06)-(Ômega Service)-(Orgânico)-(30)	1	[{"added": {}}]	22	1
1431	2026-01-07 08:20:04.649682-03	821	821 - (2026-01-06)-(Ômega Service)-(Papelão)-(30)	1	[{"added": {}}]	22	1
1432	2026-01-07 08:20:40.714711-03	822	822 - (2026-01-06)-(Ômega Service)-(Plástico)-(40)	1	[{"added": {}}]	22	1
1433	2026-01-07 08:23:00.334636-03	823	823 - (2026-01-07)-(Vale - Mina de Carajás)-(Plástico)-(1140)	1	[{"added": {}}]	22	1
1434	2026-01-07 11:38:12.650204-03	824	824 - (2026-01-07)-(Energisa)-(Madeira)-(420)	1	[{"added": {}}]	22	1
1435	2026-01-07 11:40:12.392848-03	825	825 - (2026-01-07)-(Sotreq - Parauapebas)-(Madeira)-(1740)	1	[{"added": {}}]	22	1
1436	2026-01-07 15:05:08.347752-03	89	2025-12-02 - PEM4D23 - 13650 Kg	1	[{"added": {}}]	24	1
1437	2026-01-07 15:08:24.380483-03	90	2025-12-08 - QVW5F45 - 14240 Kg	1	[{"added": {}}]	24	1
1438	2026-01-07 15:19:33.701491-03	91	2026-01-16 - PRZ3D34 - 11860 Kg	1	[{"added": {}}]	24	1
1439	2026-01-07 15:21:25.357941-03	92	2025-12-16 - PRZ3D34 - 13760 Kg	1	[{"added": {}}]	24	1
1440	2026-01-07 15:21:36.315486-03	91	2025-12-16 - PRZ3D34 - 11860 Kg	2	[{"changed": {"fields": ["Data"]}}]	24	1
1441	2026-01-07 15:23:03.098608-03	93	2025-12-16 - RWZ9B70 - 13630 Kg	1	[{"added": {}}]	24	1
1442	2026-01-07 15:25:03.872059-03	94	2026-01-29 - JBH0E45 - 11860 Kg	1	[{"added": {}}]	24	1
1443	2026-01-07 15:26:12.710481-03	94	2025-12-29 - JBH0E45 - 11860 Kg	2	[{"changed": {"fields": ["Data"]}}]	24	1
1444	2026-01-07 15:26:34.887398-03	95	2025-12-29 - JBH0E45 - 13560 Kg	1	[{"added": {}}]	24	1
1445	2026-01-07 15:27:53.297835-03	96	2026-01-07 - PRZ3D34 - 13400 Kg	1	[{"added": {}}]	24	1
1446	2026-01-07 15:48:22.077618-03	826	826 - (2026-01-07)-(FLSmidth)-(Misto de Perigosos)-(7110)	1	[{"added": {}}]	22	1
1447	2026-01-07 15:59:58.464541-03	826	826 - (2026-01-07)-(FLSmidth)-(Misto de Perigosos)-(1030)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1448	2026-01-07 16:03:09.364698-03	827	827 - (2026-01-07)-(Vale - Mina de Carajás)-(Plástico)-(3290)	1	[{"added": {}}]	22	1
1449	2026-01-07 16:05:11.186889-03	828	828 - (2026-01-07)-(Vale - Mina de Carajás)-(Papel e Papelão)-(24610)	1	[{"added": {}}]	22	1
1450	2026-01-07 16:06:39.286026-03	829	829 - (2026-01-07)-(Intertek)-(Misto de Perigosos)-(110)	1	[{"added": {}}]	22	1
1451	2026-01-07 16:30:38.084084-03	829	829 - (2026-01-07)-(Intertek)-(Misto de Perigosos)-(910)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
1452	2026-01-07 17:12:07.980051-03	830	830 - (2026-01-07)-(Vale - Serra Leste)-(Misto)-(240)	1	[{"added": {}}]	22	1
1453	2026-01-07 17:39:49.050714-03	828	828 - (2026-01-07)-(Vale - Mina de Carajás)-(Papel e Papelão)-(3240)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1454	2026-01-08 08:20:09.078395-03	831	831 - (2026-01-08)-(Vale - Mina de Carajás)-(Plástico)-(21860)	1	[{"added": {}}]	22	1
1455	2026-01-08 08:30:18.890471-03	831	831 - (2026-01-08)-(Vale - Mina de Carajás)-(Plástico)-(1620)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1456	2026-01-08 14:23:41.689823-03	832	832 - (2026-01-08)-(Geosol)-(Misto de CSAO)-(3150)	1	[{"added": {}}]	22	1
1457	2026-01-08 14:44:48.408676-03	832	832 - (2026-01-08)-(Geosol)-(Misto de CSAO)-(3150)	2	[{"changed": {"fields": ["Os"]}}]	22	1
1458	2026-01-08 15:48:17.455104-03	47	Fabio D. Gomes	1	[{"added": {}}]	20	1
1459	2026-01-08 15:58:11.784322-03	42	LQV6326	1	[{"added": {}}]	26	1
1460	2026-01-08 15:58:56.009229-03	833	833 - (2026-01-08)-(IPC)-(Plástico)-(None)	1	[{"added": {}}]	22	1
1461	2026-01-08 17:07:27.514743-03	833	833 - (2026-01-08)-(IPC)-(Plástico)-(16110)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
1462	2026-01-08 17:07:42.697215-03	833	833 - (2026-01-08)-(IPC)-(Plástico)-(16110)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
1463	2026-01-09 09:06:35.856403-03	48	Carlos Gustavo	1	[{"added": {}}]	20	1
1464	2026-01-09 09:07:52.072081-03	834	834 - (2026-01-09)-(Leopel)-(Papelão)-(None)	1	[{"added": {}}]	22	1
1465	2026-01-09 09:23:30.245889-03	835	835 - (2026-01-09)-(Cerâmica Carajás)-(Cavaco)-(21890)	1	[{"added": {}}]	22	1
1466	2026-01-09 10:43:57.55312-03	836	836 - (2026-01-09)-(Tasa Lubrificantes)-(Óleo)-(None)	1	[{"added": {}}]	22	1
1467	2026-01-09 11:26:10.131524-03	836	836 - (2026-01-09)-(Tasa Lubrificantes)-(Óleo)-(950)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
1468	2026-01-09 14:06:41.117771-03	43	FWY1G97	1	[{"added": {}}]	26	1
1469	2026-01-09 14:06:53.793816-03	834	834 - (2026-01-09)-(Leopel)-(Papelão)-(25080)	2	[{"changed": {"fields": ["Placa", "Pb"]}}]	22	1
1470	2026-01-09 14:08:27.329993-03	834	834 - (2026-01-09)-(Leopel)-(Papelão)-(25080)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
1471	2026-01-12 08:50:49.155215-03	837	837 - (2026-01-09)-(Vale - Mina de Carajás)-(Plástico)-(1510)	1	[{"added": {}}]	22	1
1472	2026-01-12 14:12:15.756096-03	838	838 - (2026-01-12)-(Plangecon)-(Misto de Perigosos)-(730)	1	[{"added": {}}]	22	1
1473	2026-01-12 15:45:50.700792-03	839	839 - (2026-01-12)-(Vale - Salobo)-(Misto)-(130)	1	[{"added": {}}]	22	1
1474	2026-01-12 15:47:53.603493-03	840	840 - (2026-01-12)-(Vale - Salobo)-(Papelão)-(30)	1	[{"added": {}}]	22	1
1475	2026-01-12 15:49:47.991249-03	841	841 - (2026-01-12)-(Vale - Salobo)-(Plástico)-(210)	1	[{"added": {}}]	22	1
1476	2026-01-12 15:51:07.804725-03	840	840 - (2026-01-12)-(Vale - Salobo)-(Papelão)-(30)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
1477	2026-01-12 15:51:13.744763-03	841	841 - (2026-01-12)-(Vale - Salobo)-(Plástico)-(210)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
1478	2026-01-12 15:52:12.512611-03	842	842 - (2026-01-12)-(Vale - Mina de Carajás)-(Plástico)-(2120)	1	[{"added": {}}]	22	1
1479	2026-01-12 15:54:28.804779-03	843	843 - (2026-01-12)-(Epiroc)-(Papelão)-(320)	1	[{"added": {}}]	22	1
1480	2026-01-13 08:51:32.302163-03	844	844 - (2026-01-12)-(Canopus Veículos)-(Misto)-(250)	1	[{"added": {}}]	22	1
1481	2026-01-13 11:10:23.963901-03	845	845 - (2026-01-13)-(Condomínio Nova Vida)-(Misto)-(860)	1	[{"added": {}}]	22	1
1482	2026-01-13 11:19:40.992213-03	846	846 - (2026-01-13)-(Sandvik)-(Papelão)-(210)	1	[{"added": {}}]	22	1
1483	2026-01-13 11:19:59.788349-03	845	845 - (2026-01-13)-(Condomínio Nova Vida)-(Misto)-(860)	2	[{"changed": {"fields": ["Os"]}}]	22	1
1484	2026-01-13 11:24:20.461862-03	847	847 - (2026-01-13)-(Sandvik)-(Misto de Perigosos)-(600)	1	[{"added": {}}]	22	1
1485	2026-01-13 11:27:45.918803-03	848	848 - (2026-01-13)-(Friboi Frigorifico JBS)-(Cavaco)-(23930)	1	[{"added": {}}]	22	1
1486	2026-01-13 11:28:21.97895-03	848	848 - (2026-01-13)-(Friboi Frigorifico JBS)-(Cavaco)-(22930)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1487	2026-01-14 08:27:41.304407-03	849	849 - (2026-01-13)-(Vale - Serra Leste)-(Plástico)-(1460)	1	[{"added": {}}]	22	1
1488	2026-01-14 08:31:37.810516-03	850	850 - (2026-01-14)-(Friboi Frigorifico JBS)-(Cavaco)-(23480)	1	[{"added": {}}]	22	1
1489	2026-01-14 14:40:44.64947-03	851	851 - (2026-01-14)-(Vale - Mina de Carajás)-(Papelão)-(1790)	1	[{"added": {}}]	22	1
1490	2026-01-14 15:32:54.050601-03	852	852 - (2026-01-14)-(Sotreq - Canaã)-(Papelão)-(440)	1	[{"added": {}}]	22	1
1491	2026-01-14 15:34:15.485611-03	853	853 - (2026-01-14)-(Sotreq - Canaã)-(Madeira)-(5970)	1	[{"added": {}}]	22	1
1492	2026-01-15 09:04:21.523809-03	853	853 - (2026-01-14)-(Sotreq - Canaã)-(Madeira)-(790)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1493	2026-01-15 09:09:07.79626-03	854	854 - (2026-01-15)-(Friboi Frigorifico JBS)-(Cavaco)-(19210)	1	[{"added": {}}]	22	1
1494	2026-01-15 09:09:14.336027-03	854	854 - (2026-01-15)-(Friboi Frigorifico JBS)-(Cavaco)-(19210)	2	[{"changed": {"fields": ["Entrada"]}}]	22	1
1495	2026-01-15 14:38:49.692396-03	855	855 - (2026-01-15)-(Vale - Mina de Carajás)-(Plástico)-(9660)	1	[{"added": {}}]	22	1
1496	2026-01-15 17:52:14.567165-03	856	856 - (2026-01-15)-(Friboi Frigorifico JBS)-(Cinzas)-(21540)	1	[{"added": {}}]	22	1
1497	2026-01-15 17:52:25.893108-03	856	856 - (2026-01-15)-(Frigol)-(Cinzas)-(21540)	2	[{"changed": {"fields": ["Cliente"]}}]	22	1
1498	2026-01-15 17:53:21.460052-03	857	857 - (2026-01-15)-(Frigol)-(Misto)-(1)	1	[{"added": {}}]	22	1
1499	2026-01-15 18:00:01.359051-03	858	858 - (2026-01-15)-(Sotreq - Canaã)-(Plástico)-(50)	1	[{"added": {}}]	22	1
1500	2026-01-15 18:00:26.957385-03	858	858 - (2026-01-15)-(Sotreq - Canaã)-(Papelão)-(60)	2	[{"changed": {"fields": ["Res\\u00edduo", "Pb", "Tara"]}}]	22	1
1501	2026-01-15 18:03:43.79128-03	856	856 - (2026-01-15)-(Frigol)-(Cinzas)-(7730)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1502	2026-01-15 18:11:01.349023-03	859	859 - (2026-01-15)-(Sotreq - Canaã)-(Plástico)-(50)	1	[{"added": {}}]	22	1
1503	2026-01-15 18:11:11.056493-03	858	858 - (2026-01-15)-(Sotreq - Canaã)-(Papelão)-(60)	2	[{"changed": {"fields": ["Os"]}}]	22	1
1504	2026-01-15 18:14:18.207193-03	860	860 - (2026-01-15)-(Litucera)-(Misto)-(13650)	1	[{"added": {}}]	22	1
1505	2026-01-15 18:17:54.150547-03	861	861 - (2026-01-15)-(Sotreq - Canaã)-(Misto)-(7040)	1	[{"added": {}}]	22	1
1506	2026-01-15 18:27:33.147829-03	861	861 - (2026-01-15)-(Sotreq - Canaã)-(Misto)-(220)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1507	2026-01-16 08:57:59.280053-03	862	862 - (2026-01-16)-(Litucera)-(Misto)-(7400)	1	[{"added": {}}]	22	1
1508	2026-01-16 10:03:30.228554-03	863	863 - (2026-01-16)-(Partage Shopping)-(Papelão)-(2930)	1	[{"added": {}}]	22	1
1509	2026-01-16 10:11:40.554725-03	9	Albino	2	[{"changed": {"fields": ["Nome", "Abrevia\\u00e7\\u00e3o", "Ativo"]}}]	20	1
1510	2026-01-16 10:12:54.479502-03	66	Reuse	1	[{"added": {}}]	19	1
1511	2026-01-16 10:14:21.06758-03	864	864 - (2026-01-16)-(Reuse)-(Plástico)-(1450)	1	[{"added": {}}]	22	1
1512	2026-01-16 14:54:20.558365-03	865	865 - (2026-01-16)-(Aena)-(Misto)-(510)	1	[{"added": {}}]	22	1
1513	2026-01-16 15:21:15.110902-03	866	866 - (2026-01-16)-(Sotreq - Parauapebas)-(Madeira)-(15380)	1	[{"added": {}}]	22	1
1514	2026-01-16 15:25:07.529186-03	867	867 - (2026-01-16)-(Vale - Mina de Carajás)-(Plástico)-(3010)	1	[{"added": {}}]	22	1
1515	2026-01-16 15:50:26.519743-03	868	868 - (2026-01-16)-(CKTR)-(Misto)-(580)	1	[{"added": {}}]	22	1
1516	2026-01-16 15:55:18.309994-03	866	866 - (2026-01-16)-(Sotreq - Parauapebas)-(Madeira)-(1870)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1517	2026-01-16 16:00:28.259563-03	869	869 - (2026-01-16)-(Canopus Veículos)-(Misto)-(1)	1	[{"added": {}}]	22	1
1518	2026-01-16 16:07:13.514868-03	869	869 - (2026-01-16)-(Canopus Veículos)-(Misto)-(-11590)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
1519	2026-01-16 16:07:20.137806-03	869	869 - (2026-01-16)-(Canopus Veículos)-(Misto)-(110)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
1520	2026-01-16 16:08:58.568631-03	869	869 - (2026-01-16)-(Canopus Veículos)-(Misto)-(70)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1521	2026-01-16 16:09:13.118707-03	869	869 - (2026-01-16)-(Canopus Veículos)-(Misto)-(70)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
1522	2026-01-19 08:28:06.144668-03	870	870 - (2026-01-16)-(KGR - Base Matriz)-(Madeira)-(460)	1	[{"added": {}}]	22	1
1523	2026-01-19 08:34:21.371023-03	871	871 - (2026-01-16)-(Cerâmica Carajás)-(Cavaco)-(19410)	1	[{"added": {}}]	22	1
1524	2026-01-19 08:41:28.127885-03	857	857 - (2026-01-15)-(Frigol)-(Misto)-(5790)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
1525	2026-01-19 08:42:25.292335-03	857	857 - (2026-01-15)-(Frigol)-(Misto)-(5490)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1526	2026-01-19 08:47:14.568979-03	872	872 - (2026-01-19)-(Vale - Mina de Carajás)-(Plástico)-(1720)	1	[{"added": {}}]	22	1
1527	2026-01-19 08:52:58.299216-03	873	873 - (2026-01-19)-(Geosol)-(Misto de Perigosos)-(640)	1	[{"added": {}}]	22	1
1528	2026-01-19 08:53:42.827893-03	874	874 - (2026-01-19)-(Geosol)-(Misto de CSAO)-(2670)	1	[{"added": {}}]	22	1
1529	2026-01-19 16:07:48.371899-03	875	875 - (2026-01-19)-(Friboi Frigorifico JBS)-(Cavaco)-(20310)	1	[{"added": {}}]	22	1
1530	2026-01-21 10:36:10.679808-03	876	876 - (2026-01-21)-(Condomínio Nova Vida)-(Misto)-(1080)	1	[{"added": {}}]	22	1
1531	2026-01-21 10:37:22.121341-03	876	876 - (2026-01-21)-(Condomínio Nova Vida)-(Misto)-(1080)	2	[{"changed": {"fields": ["Os"]}}]	22	1
1532	2026-01-21 10:38:47.029937-03	877	877 - (2026-01-21)-(Geominas)-(Misto)-(None)	1	[{"added": {}}]	22	1
1533	2026-01-21 10:53:14.402427-03	877	877 - (2026-01-21)-(Geominas)-(Misto)-(1170)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
1534	2026-01-21 16:48:49.521581-03	878	878 - (2026-01-21)-(Friboi Frigorifico JBS)-(Cavaco)-(19220)	1	[{"added": {}}]	22	1
1535	2026-01-22 08:29:52.576742-03	879	879 - (2026-01-22)-(Vale - Mina de Carajás)-(Plástico)-(6960)	1	[{"added": {}}]	22	1
1536	2026-01-22 08:37:34.060773-03	49	Jose A. G. Silva	1	[{"added": {}}]	20	1
1537	2026-01-22 08:38:19.307645-03	44	RSF0F31	1	[{"added": {}}]	26	1
1538	2026-01-22 08:38:31.451007-03	880	880 - (2026-01-22)-(Vale - Mina de Carajás)-(Plástico)-(22710)	1	[{"added": {}}]	22	1
1539	2026-01-22 08:39:36.675977-03	50	Gilson R. Santos	1	[{"added": {}}]	20	1
1540	2026-01-22 08:40:35.346366-03	881	881 - (2026-01-22)-(Vale - Mina de Carajás)-(Plástico)-(18340)	1	[{"added": {}}]	22	1
1541	2026-01-22 08:59:25.33129-03	45	PTJ6771	1	[{"added": {}}]	26	1
1542	2026-01-22 08:59:35.788361-03	881	881 - (2026-01-22)-(Vale - Mina de Carajás)-(Plástico)-(770)	2	[{"changed": {"fields": ["Placa", "Tara"]}}]	22	1
1543	2026-01-22 08:59:45.597025-03	880	880 - (2026-01-22)-(Vale - Mina de Carajás)-(Plástico)-(2200)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1544	2026-01-22 10:44:35.963065-03	67	Rip	1	[{"added": {}}]	19	1
1545	2026-01-22 10:45:25.772713-03	67	Rip	2	[{"changed": {"fields": ["Raz\\u00e3o social"]}}]	19	1
1546	2026-01-22 10:46:24.203712-03	882	882 - (2026-01-22)-(Rip)-(Misto)-(390)	1	[{"added": {}}]	22	1
1547	2026-01-22 17:41:21.252618-03	883	883 - (2026-01-22)-(Vale - Mina de Carajás)-(Plástico)-(1990)	1	[{"added": {}}]	22	1
1548	2026-01-22 18:28:52.149265-03	884	884 - (2026-01-22)-(Friboi Frigorifico JBS)-(Cavaco)-(21190)	1	[{"added": {}}]	22	1
1549	2026-01-23 08:07:26.299598-03	885	885 - (2026-01-23)-(Litucera)-(Misto)-(24770)	1	[{"added": {}}]	22	1
1550	2026-01-23 08:08:03.87587-03	885	885 - (2026-01-23)-(Litucera)-(Misto)-(11140)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1551	2026-01-23 08:39:00.915868-03	886	886 - (2026-01-23)-(Vale - Serra Leste)-(Plástico)-(1)	1	[{"added": {}}]	22	1
1552	2026-01-23 08:46:42.512353-03	887	887 - (2026-01-23)-(Vale - Mina de Carajás)-(Plástico)-(21750)	1	[{"added": {}}]	22	1
1553	2026-01-23 08:57:39.044479-03	886	886 - (2026-01-23)-(Vale - Serra Leste)-(Plástico)-(14010)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
1554	2026-01-23 09:05:20.770244-03	887	887 - (2026-01-23)-(Vale - Mina de Carajás)-(Plástico)-(1770)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1555	2026-01-23 09:06:49.693972-03	888	888 - (2026-01-23)-(VIX Ambiental)-(Misto de Perigosos)-(11000)	1	[{"added": {}}]	22	1
1556	2026-01-23 09:08:12.084816-03	886	886 - (2026-01-23)-(Vale - Serra Leste)-(Plástico)-(750)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1557	2026-01-23 09:30:03.205225-03	889	889 - (2026-01-23)-(Intertek)-(Misto)-(17590)	1	[{"added": {}}]	22	1
1558	2026-01-23 09:50:23.176326-03	889	889 - (2026-01-23)-(Intertek)-(Misto)-(2880)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1559	2026-01-26 08:36:24.850703-03	890	890 - (2026-01-23)-(Geosol)-(Misto)-(15050)	1	[{"added": {}}]	22	1
1560	2026-01-26 08:39:13.341812-03	891	891 - (2026-01-23)-(Esco)-(Madeira)-(870)	1	[{"added": {}}]	22	1
1561	2026-01-26 08:41:49.627029-03	890	890 - (2026-01-23)-(Geosol)-(Misto)-(2000)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1562	2026-01-26 08:44:08.390415-03	892	892 - (2026-01-23)-(Friboi Frigorifico JBS)-(Cavaco)-(24270)	1	[{"added": {}}]	22	1
1563	2026-01-26 08:53:10.769369-03	893	893 - (2026-01-23)-(Aena)-(Misto de CSAO)-(3022)	1	[{"added": {}}]	22	1
1564	2026-01-26 08:53:45.876328-03	893	893 - (2026-01-23)-(Aena)-(Misto de CSAO)-(3022)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
1565	2026-01-26 09:25:14.940606-03	893	893 - (2026-01-23)-(Aena)-(Misto de CSAO)-(3022)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
1566	2026-01-26 09:25:33.725616-03	893	893 - (2026-01-23)-(Aena)-(Misto de CSAO)-(3022)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
1567	2026-01-26 09:27:37.79477-03	68	Transloc	1	[{"added": {}}]	19	1
1568	2026-01-26 09:27:45.106297-03	893	893 - (2026-01-23)-(Transloc)-(Misto de CSAO)-(3022)	2	[{"changed": {"fields": ["Cliente"]}}]	22	1
1569	2026-01-26 09:43:53.859171-03	893	893 - (2026-01-23)-(Transloc)-(Misto de CSAO)-(3022)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
1570	2026-01-26 09:51:56.277423-03	894	894 - (2026-01-26)-(Vale - Mina de Carajás)-(Plástico)-(3850)	1	[{"added": {}}]	22	1
1571	2026-01-26 09:53:22.304224-03	895	895 - (2026-01-26)-(Vale - Mina de Carajás)-(Plástico)-(1)	1	[{"added": {}}]	22	1
1572	2026-01-26 09:53:58.550544-03	896	896 - (2026-01-26)-(Vale - Mina de Carajás)-(Plástico)-(6820)	1	[{"added": {}}]	22	1
1573	2026-01-26 09:55:22.724269-03	895	895 - (2026-01-26)-(Vale - Mina de Carajás)-(Plástico)-(2150)	2	[{"changed": {"fields": ["Pb", "Mtr"]}}]	22	1
1574	2026-01-26 09:59:30.446846-03	897	897 - (2026-01-26)-(Civil Master)-(Misto)-(1920)	1	[{"added": {}}]	22	1
1575	2026-01-26 10:02:05.124648-03	898	898 - (2026-01-26)-(Ômega Service)-(Misto de Perigosos)-(None)	1	[{"added": {}}]	22	1
1576	2026-01-26 10:46:53.625738-03	899	899 - (2026-01-26)-(Epiroc)-(Plástico)-(350)	1	[{"added": {}}]	22	1
1577	2026-01-26 10:51:15.273396-03	900	900 - (2026-01-26)-(Epiroc)-(Papelão)-(13310)	1	[{"added": {}}]	22	1
1578	2026-01-26 10:58:02.875898-03	900	900 - (2026-01-26)-(Epiroc)-(Papelão)-(160)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1579	2026-01-26 11:43:58.830596-03	898	898 - (2026-01-26)-(Ômega Service)-(Misto de CSAO)-(730)	2	[{"changed": {"fields": ["Res\\u00edduo", "Pb"]}}]	22	1
1580	2026-01-26 15:55:10.150838-03	901	901 - (2026-01-26)-(Geosol)-(Misto)-(450)	1	[{"added": {}}]	22	1
1581	2026-01-26 17:09:41.537301-03	902	902 - (2026-01-26)-(KGR - Pátio 2)-(Sucata Metálica Ferrosa)-(16370)	1	[{"added": {}}]	22	1
1582	2026-01-26 17:28:00.841766-03	902	902 - (2026-01-26)-(KGR - Pátio 2)-(Sucata Metálica Ferrosa)-(3330)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1583	2026-01-26 17:39:22.933227-03	97	2026-01-15 - JBH0E45 - 13810 Kg	1	[{"added": {}}]	24	1
1584	2026-01-26 17:39:52.208235-03	98	2026-01-16 - RWZ9B70 - 11550 Kg	1	[{"added": {}}]	24	1
1585	2026-01-26 17:40:30.344543-03	99	2026-01-16 - RWZ9B70 - 13510 Kg	1	[{"added": {}}]	24	1
1586	2026-01-26 18:14:50.356923-03	903	903 - (2026-01-26)-(Geosol)-(Misto de CSAO)-(3100)	1	[{"added": {}}]	22	1
1587	2026-01-27 08:30:01.494224-03	904	904 - (2026-01-27)-(Vale - Mina de Carajás)-(Plástico)-(1170)	1	[{"added": {}}]	22	1
1588	2026-01-27 09:29:12.43142-03	905	905 - (2026-01-27)-(Friboi Frigorifico JBS)-(Cavaco)-(22180)	1	[{"added": {}}]	22	1
1589	2026-01-27 10:21:21.583436-03	906	906 - (2026-01-27)-(Rip)-(Misto)-(14540)	1	[{"added": {}}]	22	1
1590	2026-01-27 11:14:59.37881-03	906	906 - (2026-01-27)-(Rip)-(Misto)-(1230)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1591	2026-01-27 14:19:35.922476-03	907	907 - (2026-01-27)-(Condomínio Nova Vida)-(Misto)-(13320)	1	[{"added": {}}]	22	1
1592	2026-01-27 14:30:09.441992-03	907	907 - (2026-01-27)-(Condomínio Nova Vida)-(Misto)-(700)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1593	2026-01-28 08:15:28.128681-03	908	908 - (2026-01-28)-(Vale - Mina de Carajás)-(Papel e Papelão)-(18540)	1	[{"added": {}}]	22	1
1594	2026-01-28 08:15:33.673286-03	908	908 - (2026-01-28)-(Vale - Mina de Carajás)-(Papel e Papelão)-(18540)	2	[{"changed": {"fields": ["Entrada"]}}]	22	1
1595	2026-01-28 08:28:55.891863-03	908	908 - (2026-01-28)-(Vale - Mina de Carajás)-(Papel e Papelão)-(2120)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1596	2026-01-28 08:46:21.19372-03	909	909 - (2026-01-28)-(Geominas)-(Misto)-(480)	1	[{"added": {}}]	22	1
1597	2026-01-28 08:47:19.173052-03	909	909 - (2026-01-28)-(Geominas)-(Misto)-(480)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
1598	2026-01-28 09:42:47.543605-03	909	909 - (2026-01-28)-(Geosol)-(Misto)-(480)	2	[{"changed": {"fields": ["Cliente"]}}]	22	1
1599	2026-01-28 14:46:49.304529-03	910	910 - (2026-01-28)-(Plangecon)-(Misto de Perigosos)-(740)	1	[{"added": {}}]	22	1
1600	2026-01-28 16:07:04.810721-03	911	911 - (2026-01-28)-(Sotreq - Parauapebas)-(Madeira)-(3130)	1	[{"added": {}}]	22	1
1601	2026-01-28 17:50:06.377403-03	912	912 - (2026-01-28)-(Taipy Construções)-(Misto de Perigosos)-(80)	1	[{"added": {}}]	22	1
1602	2026-01-28 17:52:23.986797-03	913	913 - (2026-01-28)-(Hidral Press)-(Misto de Perigosos)-(430)	1	[{"added": {}}]	22	1
1603	2026-01-28 17:56:35.781745-03	914	914 - (2026-01-28)-(FLSmidth)-(Misto de Perigosos)-(790)	1	[{"added": {}}]	22	1
1604	2026-01-28 18:08:27.025017-03	52	Elissando C. Sales	1	[{"added": {}}]	20	1
1605	2026-01-28 18:08:31.873535-03	914	914 - (2026-01-28)-(FLSmidth)-(Misto de Perigosos)-(790)	2	[{"changed": {"fields": ["Motorista"]}}]	22	1
1606	2026-01-28 18:08:44.829297-03	913	913 - (2026-01-28)-(Hidral Press)-(Misto de Perigosos)-(430)	2	[{"changed": {"fields": ["Motorista"]}}]	22	1
1607	2026-01-28 18:08:55.778923-03	912	912 - (2026-01-28)-(Taipy Construções)-(Misto de Perigosos)-(80)	2	[{"changed": {"fields": ["Motorista"]}}]	22	1
1608	2026-01-28 18:09:09.136059-03	910	910 - (2026-01-28)-(Plangecon)-(Misto de Perigosos)-(740)	2	[{"changed": {"fields": ["Motorista"]}}]	22	1
1609	2026-01-29 08:50:31.539955-03	915	915 - (2026-01-29)-(Friboi Frigorifico JBS)-(Cavaco)-(21320)	1	[{"added": {}}]	22	1
1610	2026-01-29 09:46:17.426557-03	916	916 - (2026-01-29)-(OZ - Antas Norte)-(Misto)-(600)	1	[{"added": {}}]	22	1
1611	2026-01-29 10:36:58.233725-03	917	917 - (2026-01-29)-(Plangecon)-(Papelão)-(60)	1	[{"added": {}}]	22	1
1612	2026-01-29 10:37:46.543986-03	918	918 - (2026-01-29)-(Plangecon)-(Plástico)-(100)	1	[{"added": {}}]	22	1
1613	2026-01-29 11:33:32.611836-03	919	919 - (2026-01-29)-(Plangecon)-(Misto)-(9650)	1	[{"added": {}}]	22	1
1614	2026-01-29 11:34:19.239672-03	919	919 - (2026-01-29)-(Plangecon)-(Misto)-(9650)	2	[]	22	1
1615	2026-01-29 11:39:44.222944-03	919	919 - (2026-01-29)-(Plangecon)-(Misto)-(110)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1616	2026-01-29 11:46:54.233552-03	920	920 - (2026-01-29)-(FLSmidth)-(Misto)-(13610)	1	[{"added": {}}]	22	1
1617	2026-01-29 14:10:14.589146-03	921	921 - (2026-01-29)-(FLSmidth)-(Misto)-(1)	1	[{"added": {}}]	22	1
1618	2026-01-29 14:23:42.343322-03	920	920 - (2026-01-29)-(FLSmidth)-(Misto)-(200)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1619	2026-01-29 14:24:16.618044-03	920	920 - (2026-01-29)-(FLSmidth)-(Plástico)-(200)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
1620	2026-01-29 14:29:17.737575-03	921	921 - (2026-01-29)-(FLSmidth)-(Misto)-(13410)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
1621	2026-01-29 14:40:49.317073-03	921	921 - (2026-01-29)-(FLSmidth)-(Misto)-(100)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1622	2026-01-29 17:49:31.778394-03	922	922 - (2026-01-29)-(Sandvik)-(Misto)-(610)	1	[{"added": {}}]	22	1
1623	2026-01-29 17:50:42.160127-03	923	923 - (2026-01-29)-(Canopus Veículos)-(Misto)-(1)	1	[{"added": {}}]	22	1
1624	2026-01-29 17:55:23.550212-03	924	924 - (2026-01-29)-(KGR - Base Matriz)-(Sucata Metálica Ferrosa)-(1590)	1	[{"added": {}}]	22	1
1625	2026-01-29 17:57:24.259878-03	925	925 - (2026-01-29)-(Sotreq - Canaã)-(Madeira)-(7460)	1	[{"added": {}}]	22	1
1626	2026-01-29 18:18:39.364587-03	925	925 - (2026-01-29)-(Sotreq - Canaã)-(Madeira)-(600)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1627	2026-01-30 08:38:43.978549-03	923	923 - (2026-01-30)-(Canopus Veículos)-(Misto)-(330)	2	[{"changed": {"fields": ["Data", "Pb", "Tara"]}}]	22	1
1628	2026-01-30 08:39:51.435195-03	926	926 - (2026-01-30)-(Vale - Mina de Carajás)-(Plástico)-(1190)	1	[{"added": {}}]	22	1
1629	2026-01-30 08:49:28.742499-03	53	Hidelmario M. Lima	1	[{"added": {}}]	20	1
1630	2026-01-30 08:50:35.205379-03	46	QMF9J23	1	[{"added": {}}]	26	1
1631	2026-01-30 08:51:09.859291-03	927	927 - (2026-01-30)-(IPC)-(Plástico Rígido)-(None)	1	[{"added": {}}]	22	1
1632	2026-01-30 09:12:19.767349-03	928	928 - (2026-01-30)-(Vale - Serra Leste)-(Papel e Papelão)-(22470)	1	[{"added": {}}]	22	1
1633	2026-01-30 09:14:05.29623-03	927	927 - (2026-01-30)-(IPC)-(Plástico Rígido)-(None)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1634	2026-01-30 09:14:24.526754-03	928	928 - (2026-01-30)-(Vale - Serra Leste)-(Papel e Papelão)-(1620)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
1635	2026-01-30 09:18:37.174807-03	929	929 - (2026-01-30)-(Vale - Serra Leste)-(Plástico Maleável)-(21070)	1	[{"added": {}}]	22	1
1636	2026-01-30 09:18:51.038509-03	929	929 - (2026-01-30)-(Vale - Serra Leste)-(Plástico Rígido)-(21070)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
1637	2026-01-30 09:38:08.526106-03	930	930 - (2026-01-30)-(Geominas)-(Madeira)-(12640)	1	[{"added": {}}]	22	1
1638	2026-01-30 09:45:39.722757-03	929	929 - (2026-01-30)-(Vale - Serra Leste)-(Plástico Rígido)-(2210)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1639	2026-01-30 09:47:36.355947-03	54	Antonio W. Conceição	1	[{"added": {}}]	20	1
1640	2026-01-30 09:47:57.946838-03	47	PTJ4957	1	[{"added": {}}]	26	1
1641	2026-01-30 09:48:04.344988-03	929	929 - (2026-01-30)-(Vale - Mina de Carajás)-(Plástico Rígido)-(2210)	2	[{"changed": {"fields": ["Cliente", "Motorista", "Placa"]}}]	22	1
1642	2026-01-30 09:49:52.524717-03	927	927 - (2026-01-30)-(IPC)-(Plástico)-(None)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
1643	2026-01-30 10:03:00.337648-03	931	931 - (2026-01-30)-(Partage Shopping)-(Papelão)-(13770)	1	[{"added": {}}]	22	1
1644	2026-01-30 10:03:16.111965-03	930	930 - (2026-01-30)-(Geominas)-(Madeira)-(320)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1645	2026-01-30 10:04:52.393056-03	930	930 - (2026-01-30)-(Geominas)-(Madeira)-(320)	2	[{"changed": {"fields": ["Os"]}}]	22	1
1646	2026-01-30 10:35:56.011794-03	931	931 - (2026-01-30)-(Partage Shopping)-(Papelão)-(2320)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1647	2026-01-30 14:13:16.617605-03	48	SZU3B98	1	[{"added": {}}]	26	1
1648	2026-01-30 14:14:33.200113-03	12	SZU3D98	2	[{"changed": {"fields": ["Tipo"]}}]	26	1
1649	2026-01-30 14:15:22.844122-03	932	932 - (2026-01-30)-(Reuse)-(Plástico)-(970)	1	[{"added": {}}]	22	1
1650	2026-01-30 14:20:28.232315-03	933	933 - (2026-01-30)-(Sotreq - Parauapebas)-(Madeira)-(2240)	1	[{"added": {}}]	22	1
1651	2026-01-30 14:25:31.43897-03	934	934 - (2026-01-30)-(Aena)-(Misto)-(610)	1	[{"added": {}}]	22	1
1652	2026-01-30 14:28:35.856423-03	927	927 - (2026-01-30)-(IPC)-(Plástico Rígido)-(2150)	2	[{"changed": {"fields": ["Res\\u00edduo", "Pb", "Adi\\u00e7\\u00e3o"]}}]	22	1
1653	2026-01-30 14:54:17.82416-03	935	935 - (2026-01-30)-(IPC)-(Plástico Rígido)-(720)	1	[{"added": {}}]	22	1
1654	2026-01-30 14:54:52.864056-03	935	935 - (2026-01-30)-(IPC)-(Plástico Rígido)-(720)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
1655	2026-01-30 15:01:36.42779-03	936	936 - (2026-01-30)-(IPC)-(Plástico Rígido)-(1660)	1	[{"added": {}}]	22	1
1656	2026-01-30 15:24:49.846623-03	937	937 - (2026-01-30)-(IPC)-(Plástico Rígido)-(840)	1	[{"added": {}}]	22	1
1657	2026-01-30 16:35:17.538533-03	938	938 - (2026-01-30)-(IPC)-(Plástico Rígido)-(1760)	1	[{"added": {}}]	22	1
1658	2026-01-30 16:53:54.83327-03	939	939 - (2026-01-30)-(Plangecon)-(Madeira)-(13040)	1	[{"added": {}}]	22	1
1659	2026-01-30 17:03:59.362062-03	940	940 - (2026-01-30)-(Litucera)-(Misto)-(11890)	1	[{"added": {}}]	22	1
1660	2026-01-30 17:21:33.751507-03	939	939 - (2026-01-30)-(Plangecon)-(Madeira)-(640)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1661	2026-01-30 17:24:18.292205-03	941	941 - (2026-01-30)-(Vale - Mina de Carajás)-(Plástico)-(19040)	1	[{"added": {}}]	22	1
1662	2026-01-30 17:25:10.245266-03	942	942 - (2026-01-30)-(Vale - Mina de Carajás)-(Plástico)-(23110)	1	[{"added": {}}]	22	1
1663	2026-02-02 08:26:12.736708-03	943	943 - (2026-01-30)-(Cerâmica Carajás)-(Cavaco)-(19470)	1	[{"added": {}}]	22	1
1664	2026-02-02 08:26:41.014024-03	941	941 - (2026-01-30)-(Vale - Mina de Carajás)-(Plástico)-(1230)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1665	2026-02-02 08:34:53.36346-03	942	942 - (2026-01-30)-(Vale - Mina de Carajás)-(Plástico)-(2660)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1666	2026-02-02 17:42:21.809669-03	69	Harpia	1	[{"added": {}}]	19	1
1667	2026-02-02 17:48:10.537233-03	944	944 - (2026-02-02)-(Harpia)-(Misto de CSAO)-(2140)	1	[{"added": {}}]	22	1
1668	2026-02-02 18:10:27.228385-03	945	945 - (2026-02-02)-(Vale - Mina de Carajás)-(Plástico)-(4450)	1	[{"added": {}}]	22	1
1669	2026-02-02 18:12:49.7787-03	946	946 - (2026-02-02)-(Vale - Mina de Carajás)-(Plástico)-(5270)	1	[{"added": {}}]	22	1
1670	2026-02-03 10:04:35.541546-03	947	947 - (2026-02-03)-(Condomínio Nova Vida)-(Misto)-(13160)	1	[{"added": {}}]	22	1
1671	2026-02-03 10:10:02.403968-03	947	947 - (2026-02-03)-(Condomínio Nova Vida)-(Misto)-(820)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1672	2026-02-03 11:07:23.348137-03	947	947 - (2026-02-03)-(Condomínio Nova Vida)-(Misto)-(820)	2	[{"changed": {"fields": ["Placa"]}}]	22	1
1673	2026-02-03 14:34:18.248073-03	948	948 - (2026-02-03)-(Ômega Service)-(Misto de Perigosos)-(7790)	1	[{"added": {}}]	22	1
1674	2026-02-03 15:12:22.578501-03	948	948 - (2026-02-03)-(Ômega Service)-(Misto de Perigosos)-(740)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1675	2026-02-04 08:46:04.107889-03	949	949 - (2026-02-04)-(Geosol)-(Misto de CSAO)-(2810)	1	[{"added": {}}]	22	1
1676	2026-02-04 08:52:38.155362-03	950	950 - (2026-02-04)-(Vale - Mina de Carajás)-(Plástico)-(24450)	1	[{"added": {}}]	22	1
1677	2026-02-04 10:02:37.523277-03	950	950 - (2026-02-04)-(Vale - Mina de Carajás)-(Plástico)-(2990)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1678	2026-02-04 16:46:54.73751-03	951	951 - (2026-02-04)-(Vale - Mina de Carajás)-(Plástico)-(24230)	1	[{"added": {}}]	22	1
1679	2026-02-04 18:11:42.646255-03	951	951 - (2026-02-04)-(Vale - Mina de Carajás)-(Plástico)-(2810)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1680	2026-02-05 08:44:16.078037-03	952	952 - (2026-02-05)-(Vale - Mina de Carajás)-(Plástico)-(6480)	1	[{"added": {}}]	22	1
1681	2026-02-05 10:28:26.806127-03	953	953 - (2026-02-05)-(PA PME Gabinete do Comando Geral)-(Misto)-(370)	1	[{"added": {}}]	22	1
1682	2026-02-05 10:43:23.325499-03	954	954 - (2026-02-05)-(Canopus Veículos)-(Misto)-(120)	1	[{"added": {}}]	22	1
1683	2026-02-05 18:10:44.146659-03	955	955 - (2026-02-05)-(Vale - Mina de Carajás)-(Plástico)-(3480)	1	[{"added": {}}]	22	1
1684	2026-02-05 18:15:31.09019-03	956	956 - (2026-02-05)-(Geosol)-(Misto de CSAO)-(2420)	1	[{"added": {}}]	22	1
1685	2026-02-06 11:54:51.545896-03	957	957 - (2026-02-06)-(Sotreq - Parauapebas)-(Madeira)-(15670)	1	[{"added": {}}]	22	1
1686	2026-02-06 11:55:29.182494-03	958	958 - (2026-02-06)-(Plangecon)-(Misto)-(13630)	1	[{"added": {}}]	22	1
1687	2026-02-06 15:01:00.183366-03	957	957 - (2026-02-06)-(Sotreq - Parauapebas)-(Madeira)-(2160)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1688	2026-02-06 15:04:39.240046-03	958	958 - (2026-02-06)-(Plangecon)-(Misto)-(590)	2	[{"changed": {"fields": ["Tara", "Os"]}}]	22	1
1689	2026-02-06 15:44:08.11945-03	958	958 - (2026-02-06)-(Plangecon)-(Misto de Perigosos)-(590)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
1690	2026-02-06 16:57:16.813243-03	959	959 - (2026-02-06)-(CKTR)-(Misto)-(13050)	1	[{"added": {}}]	22	1
1691	2026-02-06 16:59:26.184557-03	960	960 - (2026-02-06)-(Litucera)-(Misto)-(4040)	1	[{"added": {}}]	22	1
1692	2026-02-06 17:00:07.93676-03	960	960 - (2026-02-06)-(Litucera)-(Misto)-(4040)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
1693	2026-02-06 17:37:35.982839-03	961	961 - (2026-02-06)-(KGR - Base Matriz)-(Misto)-(14140)	1	[{"added": {}}]	22	1
1694	2026-02-06 17:48:30.150547-03	960	960 - (2026-02-06)-(Litucera)-(Misto)-(6560)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
1695	2026-02-09 14:17:00.985245-03	961	961 - (2026-02-06)-(KGR - Base Matriz)-(Misto)-(1370)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1696	2026-02-09 14:23:41.526164-03	962	962 - (2026-02-09)-(KGR - Base Matriz)-(Sucata Metálica Ferrosa)-(1090)	1	[{"added": {}}]	22	1
1697	2026-02-09 14:24:41.408552-03	961	961 - (2026-02-06)-(KGR - Pátio 2)-(Misto)-(1370)	2	[{"changed": {"fields": ["Cliente"]}}]	22	1
1698	2026-02-09 14:47:35.678985-03	963	963 - (2026-02-09)-(OZ - Pedra Branca)-(Plástico)-(350)	1	[{"added": {}}]	22	1
1699	2026-02-09 14:50:00.622224-03	964	964 - (2026-02-09)-(Hidral Press)-(Misto)-(400)	1	[{"added": {}}]	22	1
1700	2026-02-09 16:18:04.203527-03	965	965 - (2026-02-09)-(Vale - Mina de Carajás)-(Papel e Papelão)-(4460)	1	[{"added": {}}]	22	1
1701	2026-02-09 16:24:10.485746-03	966	966 - (2026-02-09)-(Armac)-(Madeira)-(820)	1	[{"added": {}}]	22	1
1702	2026-02-09 16:25:01.235925-03	966	966 - (2026-02-09)-(Armac)-(Madeira)-(820)	2	[{"changed": {"fields": ["Os"]}}]	22	1
1703	2026-02-10 08:13:01.293316-03	967	967 - (2026-02-10)-(Vale - Mina de Carajás)-(Papel e Papelão)-(4070)	1	[{"added": {}}]	22	1
1704	2026-02-10 08:13:12.547008-03	967	967 - (2026-02-09)-(Vale - Mina de Carajás)-(Papel e Papelão)-(4070)	2	[{"changed": {"fields": ["Data"]}}]	22	1
1705	2026-02-10 09:04:01.777397-03	968	968 - (2026-02-10)-(Vale - Mina de Carajás)-(Papel e Papelão)-(22920)	1	[{"added": {}}]	22	1
1706	2026-02-10 09:26:51.338967-03	968	968 - (2026-02-10)-(Vale - Mina de Carajás)-(Papel e Papelão)-(2480)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1707	2026-02-10 16:00:44.550261-03	969	969 - (2026-02-10)-(VIX Ambiental)-(Misto de Perigosos)-(12300)	1	[{"added": {}}]	22	1
1708	2026-02-10 16:01:18.978858-03	969	969 - (2026-02-10)-(VIX Ambiental)-(Misto de Perigosos)-(12300)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
1709	2026-02-10 16:06:29.585453-03	970	970 - (2026-02-10)-(Geosol)-(Misto de Perigosos)-(580)	1	[{"added": {}}]	22	1
1710	2026-02-10 17:14:44.828973-03	971	971 - (2026-02-10)-(Vale - Mina de Carajás)-(Plástico)-(2440)	1	[{"added": {}}]	22	1
1711	2026-02-11 08:21:02.265051-03	972	972 - (2026-02-11)-(Vale - Mina de Carajás)-(Papel e Papelão)-(2210)	1	[{"added": {}}]	22	1
1712	2026-02-11 08:24:35.184061-03	973	973 - (2026-02-11)-(Vale - Mina de Carajás)-(Papel e Papelão)-(None)	1	[{"added": {}}]	22	1
1713	2026-02-11 08:36:30.474723-03	973	973 - (2026-02-11)-(Vale - Mina de Carajás)-(Papel e Papelão)-(22050)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
1714	2026-02-11 10:55:10.447297-03	973	973 - (2026-02-11)-(Vale - Mina de Carajás)-(Papel e Papelão)-(3280)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1715	2026-02-11 15:26:01.288688-03	974	974 - (2026-02-11)-(Vale - Mina de Carajás)-(Plástico)-(8740)	1	[{"added": {}}]	22	1
1716	2026-02-11 15:31:28.470367-03	975	975 - (2026-02-11)-(Condomínio Nova Vida)-(Misto)-(810)	1	[{"added": {}}]	22	1
1717	2026-02-11 15:51:36.966524-03	976	976 - (2026-02-11)-(Vale - Salobo)-(Madeira)-(14230)	1	[{"added": {}}]	22	1
1718	2026-02-11 16:07:00.358345-03	977	977 - (2026-02-11)-(Traterra)-(Misto)-(520)	1	[{"added": {}}]	22	1
1719	2026-02-11 17:03:34.136307-03	978	978 - (2026-02-11)-(Sotreq - Parauapebas)-(Madeira)-(15170)	1	[{"added": {}}]	22	1
1720	2026-02-11 17:26:16.335967-03	979	979 - (2026-02-11)-(Geosol)-(Misto de CSAO)-(2960)	1	[{"added": {}}]	22	1
1721	2026-02-11 17:44:14.156015-03	978	978 - (2026-02-11)-(Sotreq - Parauapebas)-(Madeira)-(1660)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1722	2026-02-11 17:53:10.481514-03	977	977 - (2026-02-11)-(Traterra)-(Misto)-(520)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
1723	2026-02-12 08:27:55.414677-03	976	976 - (2026-02-11)-(Vale - Salobo)-(Madeira)-(720)	2	[{"changed": {"fields": ["Tara", "Adi\\u00e7\\u00e3o"]}}]	22	1
1724	2026-02-12 08:38:04.318547-03	980	980 - (2026-02-12)-(Vale - Mina de Carajás)-(Madeira)-(26470)	1	[{"added": {}}]	22	1
1725	2026-02-12 08:47:34.018962-03	980	980 - (2026-02-12)-(Vale - Mina de Carajás)-(Madeira)-(7770)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1726	2026-02-12 08:50:44.771983-03	980	980 - (2026-02-12)-(Vale - Mina de Carajás)-(Plástico)-(7770)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
1727	2026-02-12 17:47:54.817408-03	981	981 - (2026-02-12)-(Geosol)-(Misto de Perigosos)-(6770)	1	[{"added": {}}]	22	1
1728	2026-02-12 17:50:12.25986-03	982	982 - (2026-02-12)-(Tecnoloc)-(Misto de Perigosos)-(None)	1	[{"added": {}}]	22	1
1729	2026-02-12 18:17:35.298383-03	981	981 - (2026-02-12)-(Geosol)-(Misto de Perigosos)-(620)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1730	2026-02-12 18:22:00.389771-03	982	982 - (2026-02-12)-(Tecnoloc)-(Misto de Perigosos)-(6150)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
1731	2026-02-13 08:33:36.000297-03	983	983 - (2026-02-13)-(Vale - Mina de Carajás)-(Plástico)-(21250)	1	[{"added": {}}]	22	1
1732	2026-02-13 08:35:38.99462-03	984	984 - (2026-02-13)-(Vale - Mina de Carajás)-(Plástico)-(20730)	1	[{"added": {}}]	22	1
1733	2026-02-13 08:43:48.776109-03	982	982 - (2026-02-12)-(Tecnoloc)-(Misto de Perigosos)-(810)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1734	2026-02-13 08:48:21.935298-03	985	985 - (2026-02-13)-(Hidral Press)-(Misto de Perigosos)-(5340)	1	[{"added": {}}]	22	1
1735	2026-02-13 08:50:05.08308-03	985	985 - (2026-02-13)-(Hidral Press)-(Misto de Perigosos)-(2070)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1736	2026-02-13 08:50:16.725786-03	985	985 - (2026-02-13)-(Hidral Press)-(Misto de Perigosos)-(70)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1737	2026-02-13 08:56:06.22632-03	985	985 - (2026-02-13)-(Hidral Press)-(Misto de Perigosos)-(240)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1738	2026-02-13 09:23:57.839876-03	983	983 - (2026-02-13)-(Vale - Mina de Carajás)-(Plástico)-(1480)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1739	2026-02-13 09:24:09.361604-03	984	984 - (2026-02-13)-(Vale - Mina de Carajás)-(Plástico)-(2070)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1740	2026-02-13 09:28:04.846018-03	986	986 - (2026-02-13)-(Vale - Serra Leste)-(Plástico)-(None)	1	[{"added": {}}]	22	1
1741	2026-02-13 09:50:45.780695-03	986	986 - (2026-02-13)-(Vale - Serra Leste)-(Plástico)-(None)	3		22	1
1742	2026-02-13 14:11:41.937232-03	987	987 - (2026-02-13)-(Aena)-(Misto)-(590)	1	[{"added": {}}]	22	1
1743	2026-02-13 14:20:39.867203-03	988	988 - (2026-02-13)-(Vale - Mina de Carajás)-(Plástico)-(6910)	1	[{"added": {}}]	22	1
1744	2026-02-13 15:04:02.398571-03	990	990 - (2026-02-13)-(Tecnoloc)-(None)-(None)	1	[{"added": {}}]	22	1
1745	2026-02-13 17:28:41.646101-03	991	991 - (2026-02-13)-(Vale - Mina de Carajás)-(Plástico)-(27100)	1	[{"added": {}}]	22	1
1746	2026-02-13 17:36:47.526525-03	992	992 - (2026-02-13)-(VIX Ambiental)-(Misto de Perigosos)-(12990)	1	[{"added": {}}]	22	1
1747	2026-02-13 17:45:25.954992-03	991	991 - (2026-02-13)-(Vale - Mina de Carajás)-(Plástico)-(9020)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1748	2026-02-13 17:45:43.049169-03	990	990 - (2026-02-13)-(Tecnoloc)-(None)-(None)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1749	2026-02-13 17:47:25.204903-03	794	794 - (2025-12-29)-(VIX Ambiental)-(Misto de Perigosos)-(11960)	2	[{"changed": {"fields": ["Entrada"]}}]	22	1
1750	2026-02-13 17:47:29.822957-03	719	719 - (2025-12-11)-(VIX Ambiental)-(Misto de Perigosos)-(14040)	2	[{"changed": {"fields": ["Entrada"]}}]	22	1
1751	2026-02-13 17:47:59.705887-03	969	969 - (2026-02-10)-(VIX Ambiental)-(Misto de Perigosos)-(12300)	3		22	1
1752	2026-02-16 09:19:57.657774-03	993	993 - (2026-02-16)-(Friboi Frigorifico JBS)-(Cavaco)-(23830)	1	[{"added": {}}]	22	1
1753	2026-02-16 09:25:27.526597-03	990	990 - (2026-02-13)-(Tecnoloc)-(Misto de CSAO)-(2760)	2	[{"changed": {"fields": ["Res\\u00edduo", "Pb", "Os"]}}]	22	1
1754	2026-02-16 15:01:00.030742-03	994	994 - (2026-02-16)-(Geosol)-(Misto de Perigosos)-(900)	1	[{"added": {}}]	22	1
1755	2026-02-16 15:06:04.616839-03	995	995 - (2026-02-16)-(Civil Master)-(Misto)-(1300)	1	[{"added": {}}]	22	1
1756	2026-02-16 17:16:08.660151-03	959	959 - (2026-02-06)-(CKTR)-(Misto)-(280)	2	[{"changed": {"fields": ["Tara", "Respons\\u00e1vel"]}}]	22	1
1757	2026-02-16 17:17:50.46244-03	959	959 - (2026-02-06)-(CKTR)-(Misto)-(280)	2	[]	22	1
1758	2026-02-18 08:20:56.337948-03	996	996 - (2026-02-18)-(Vale - Mina de Carajás)-(Papel e Papelão)-(23040)	1	[{"added": {}}]	22	1
1759	2026-02-18 09:42:02.839218-03	996	996 - (2026-02-18)-(Vale - Mina de Carajás)-(Papel e Papelão)-(3290)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1760	2026-02-18 10:06:27.871202-03	997	997 - (2026-02-18)-(Condomínio Nova Vida)-(Misto)-(770)	1	[{"added": {}}]	22	1
1761	2026-02-18 10:39:05.392576-03	998	998 - (2026-02-18)-(Cerâmica Carajás)-(Cavaco)-(21760)	1	[{"added": {}}]	22	1
1762	2026-02-18 11:02:39.663362-03	999	999 - (2026-02-18)-(Partage Shopping)-(Orgânico)-(14200)	1	[{"added": {}}]	22	1
1763	2026-02-18 11:17:26.981486-03	999	999 - (2026-02-18)-(Partage Shopping)-(Orgânico)-(1380)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1764	2026-02-18 15:43:07.871618-03	1000	1000 - (2026-02-18)-(Plangecon)-(Plástico)-(9700)	1	[{"added": {}}]	22	1
1765	2026-02-18 15:45:36.962759-03	1000	1000 - (2026-02-18)-(Plangecon)-(Plástico)-(190)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1766	2026-02-18 15:47:04.760829-03	1000	1000 - (2026-02-18)-(Plangecon)-(Plástico)-(190)	2	[{"changed": {"fields": ["Placa"]}}]	22	1
1767	2026-02-18 17:05:47.154094-03	1001	1001 - (2026-02-18)-(Partage Shopping)-(Papelão)-(14750)	1	[{"added": {}}]	22	1
1768	2026-02-18 17:09:20.527241-03	1001	1001 - (2026-02-18)-(Partage Shopping)-(Papelão)-(2220)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1769	2026-02-19 10:55:11.988827-03	55	Natanael	1	[{"added": {}}]	20	1
1770	2026-02-19 10:59:19.281047-03	1002	1002 - (2026-02-19)-(IPC)-(Plástico)-(None)	1	[{"added": {}}]	22	1
1771	2026-02-19 11:19:47.36866-03	1002	1002 - (2026-02-19)-(IPC)-(Plástico)-(1200)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
1772	2026-02-19 11:19:56.409969-03	1002	1002 - (2026-02-19)-(IPC)-(Plástico)-(1200)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
1773	2026-02-19 11:30:47.744087-03	1003	1003 - (2026-02-19)-(IPC)-(Plástico)-(940)	1	[{"added": {}}]	22	1
1774	2026-02-19 11:47:07.018316-03	1004	1004 - (2026-02-19)-(IPC)-(Plástico)-(1250)	1	[{"added": {}}]	22	1
1775	2026-02-19 15:45:26.078922-03	1005	1005 - (2026-02-19)-(IPC)-(Plástico)-(4060)	1	[{"added": {}}]	22	1
1776	2026-02-19 15:45:44.799251-03	1004	1004 - (2026-02-19)-(IPC)-(Plástico)-(1240)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
1777	2026-02-19 15:45:51.822305-03	1005	1005 - (2026-02-19)-(IPC)-(Plástico)-(4070)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1778	2026-02-19 16:01:10.195459-03	1006	1006 - (2026-02-19)-(Traterra)-(Misto de Perigosos)-(650)	1	[{"added": {}}]	22	1
1779	2026-02-19 16:05:31.270163-03	1007	1007 - (2026-02-19)-(Plangecon)-(Misto de Perigosos)-(5550)	1	[{"added": {}}]	22	1
1780	2026-02-19 16:07:32.268095-03	1008	1008 - (2026-02-19)-(Sotreq - Parauapebas)-(Madeira)-(3100)	1	[{"added": {}}]	22	1
1781	2026-02-19 16:12:52.010144-03	1009	1009 - (2026-02-19)-(Partage Shopping)-(Orgânico)-(11020)	1	[{"added": {}}]	22	1
1782	2026-02-19 16:33:41.340577-03	1009	1009 - (2026-02-19)-(Partage Shopping)-(Orgânico)-(1020)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1783	2026-02-19 16:43:31.80847-03	1007	1007 - (2026-02-19)-(Plangecon)-(Misto de Perigosos)-(300)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1784	2026-02-19 16:54:10.50249-03	100	2026-02-18 - RWT4E53 - 20620 Kg	1	[{"added": {}}]	24	1
1785	2026-02-19 16:55:00.182857-03	101	2026-02-18 - QVW5F45 - 12530 Kg	1	[{"added": {}}]	24	1
1786	2026-02-19 16:55:33.46017-03	102	2026-02-19 - RWZ9B70 - 13400 Kg	1	[{"added": {}}]	24	1
1787	2026-02-19 16:56:51.355801-03	103	2026-02-12 - RWZ9B70 - 21510 Kg	1	[{"added": {}}]	24	1
1788	2026-02-19 17:14:59.871518-03	1010	1010 - (2026-02-19)-(Litucera)-(Misto)-(11490)	1	[{"added": {}}]	22	1
1789	2026-02-19 18:13:08.683128-03	1011	1011 - (2026-02-19)-(Frigol)-(Cinzas)-(2940)	1	[{"added": {}}]	22	1
1790	2026-02-19 18:13:36.430396-03	104	2026-02-19 - RWT4E53 - 14090 Kg	1	[{"added": {}}]	24	1
1791	2026-02-19 18:19:18.075698-03	1012	1012 - (2026-02-19)-(Frigol)-(Misto)-(1590)	1	[{"added": {}}]	22	1
1792	2026-02-20 08:59:02.585279-03	1013	1013 - (2026-02-20)-(Vale - Mina de Carajás)-(Plástico)-(870)	1	[{"added": {}}]	22	1
1793	2026-02-20 08:59:35.844856-03	1013	1013 - (2026-02-20)-(Vale - Mina de Carajás)-(Plástico)-(870)	2	[{"changed": {"fields": ["Respons\\u00e1vel", "Entrada"]}}]	22	1
1794	2026-02-20 09:01:14.472578-03	1014	1014 - (2026-02-20)-(Vale - Mina de Carajás)-(Plástico)-(9340)	1	[{"added": {}}]	22	1
1795	2026-02-20 09:58:57.460788-03	1015	1015 - (2026-02-20)-(Epiroc)-(Papel e Papelão)-(170)	1	[{"added": {}}]	22	1
1796	2026-02-20 10:03:22.195021-03	1016	1016 - (2026-02-20)-(Condomínio Nova Vida)-(Misto)-(13960)	1	[{"added": {}}]	22	1
1797	2026-02-20 10:11:47.592354-03	1016	1016 - (2026-02-20)-(Condomínio Nova Vida)-(Misto)-(1270)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1798	2026-02-20 11:38:54.25552-03	1017	1017 - (2026-02-20)-(Geominas)-(Misto)-(970)	1	[{"added": {}}]	22	1
1799	2026-02-20 16:04:24.918488-03	1018	1018 - (2026-02-20)-(Cerâmica Carajás)-(Cavaco)-(46330)	1	[{"added": {}}]	22	1
1800	2026-02-20 16:05:05.685548-03	1018	1018 - (2026-02-20)-(Cerâmica Carajás)-(Cavaco)-(24820)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1801	2026-02-23 08:18:49.567234-03	1019	1019 - (2026-02-23)-(Vale - Mina de Carajás)-(Plástico)-(22190)	1	[{"added": {}}]	22	1
1802	2026-02-23 08:58:23.917603-03	1019	1019 - (2026-02-23)-(Vale - Mina de Carajás)-(Plástico)-(1820)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1803	2026-02-23 09:04:13.728433-03	1020	1020 - (2026-02-23)-(Vale - Mina de Carajás)-(Papel e Papelão)-(25490)	1	[{"added": {}}]	22	1
1804	2026-02-23 09:06:45.983308-03	1021	1021 - (2026-02-23)-(Partage Shopping)-(Orgânico)-(14460)	1	[{"added": {}}]	22	1
1805	2026-02-23 09:29:13.533596-03	1020	1020 - (2026-02-23)-(Vale - Mina de Carajás)-(Papel e Papelão)-(3890)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1806	2026-02-23 09:29:26.045117-03	1021	1021 - (2026-02-23)-(Partage Shopping)-(Orgânico)-(1680)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1807	2026-02-23 10:52:15.669657-03	1022	1022 - (2026-02-23)-(KGR - Pátio 2)-(Misto)-(14260)	1	[{"added": {}}]	22	1
1808	2026-02-23 11:44:36.789659-03	1022	1022 - (2026-02-23)-(KGR - Pátio 2)-(Misto)-(1560)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1809	2026-02-23 18:31:59.116983-03	1023	1023 - (2026-02-23)-(Sotreq - Canaã)-(Madeira)-(1100)	1	[{"added": {}}]	22	1
1810	2026-02-24 09:05:49.832727-03	1024	1024 - (2026-02-24)-(Partage Shopping)-(Orgânico)-(13730)	1	[{"added": {}}]	22	1
1811	2026-02-24 09:22:37.693178-03	1025	1025 - (2026-02-24)-(VIX Ambiental)-(Misto de Perigosos)-(12360)	1	[{"added": {}}]	22	1
1812	2026-02-24 09:22:44.96151-03	1025	1025 - (2026-02-24)-(VIX Ambiental)-(Misto de Perigosos)-(12360)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
1813	2026-02-24 09:26:14.659814-03	1024	1024 - (2026-02-24)-(Partage Shopping)-(Orgânico)-(980)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1814	2026-02-24 09:34:29.311292-03	1026	1026 - (2026-02-24)-(Sotreq - Parauapebas)-(Madeira)-(15720)	1	[{"added": {}}]	22	1
1815	2026-02-24 09:49:37.939626-03	1026	1026 - (2026-02-24)-(Sotreq - Parauapebas)-(Madeira)-(2120)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1816	2026-02-24 09:50:26.702884-03	105	2026-02-24 - RWZ9B70 - 13600 Kg	1	[{"added": {}}]	24	1
1817	2026-02-24 11:52:18.625468-03	1027	1027 - (2026-02-24)-(Esco)-(Madeira)-(14060)	1	[{"added": {}}]	22	1
1818	2026-02-24 11:53:13.653543-03	1028	1028 - (2026-02-24)-(Condomínio Nova Vida)-(Misto)-(1)	1	[{"added": {}}]	22	1
1819	2026-02-24 11:53:32.77135-03	1028	1028 - (2026-02-24)-(Condomínio Nova Vida)-(Misto)-(1)	2	[{"changed": {"fields": ["Os"]}}]	22	1
1820	2026-02-24 14:49:31.833651-03	1027	1027 - (2026-02-24)-(Esco)-(Madeira)-(390)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1821	2026-02-24 14:53:12.867482-03	1028	1028 - (2026-02-24)-(Condomínio Nova Vida)-(Misto)-(13670)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
1822	2026-02-24 14:57:56.447756-03	1028	1028 - (2026-02-24)-(Condomínio Nova Vida)-(Misto)-(13670)	2	[]	22	1
1823	2026-02-24 15:08:01.522778-03	1029	1029 - (2026-02-24)-(Geosol)-(Misto de CSAO)-(7190)	1	[{"added": {}}]	22	1
1824	2026-02-24 15:20:42.393621-03	1028	1028 - (2026-02-24)-(Condomínio Nova Vida)-(Misto)-(860)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1825	2026-02-24 17:47:05.027272-03	1030	1030 - (2026-02-24)-(Sandvik)-(Papelão)-(250)	1	[{"added": {}}]	22	1
1826	2026-02-24 17:50:05.842716-03	1029	1029 - (2026-02-24)-(Geosol)-(Misto de CSAO)-(3100)	2	[{"changed": {"fields": ["Pb", "Tara", "Os"]}}]	22	1
1827	2026-02-24 17:52:36.48584-03	1031	1031 - (2026-02-24)-(Sandvik)-(Plástico)-(310)	1	[{"added": {}}]	22	1
1828	2026-02-24 17:53:28.902172-03	1032	1032 - (2026-02-24)-(Geosol)-(Misto de Perigosos)-(410)	1	[{"added": {}}]	22	1
1829	2026-02-24 18:44:23.785783-03	1033	1033 - (2026-02-24)-(Friboi Frigorifico JBS)-(Cavaco)-(26490)	1	[{"added": {}}]	22	1
1830	2026-02-25 08:28:18.901807-03	1034	1034 - (2026-02-25)-(Vale - Mina de Carajás)-(Plástico)-(21800)	1	[{"added": {}}]	22	1
1831	2026-02-25 08:58:44.704422-03	1034	1034 - (2026-02-25)-(Vale - Mina de Carajás)-(Plástico)-(2020)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1832	2026-02-25 09:02:01.261629-03	1035	1035 - (2026-02-25)-(Intertek)-(Misto)-(17700)	1	[{"added": {}}]	22	1
1833	2026-02-25 14:17:54.995777-03	49	IRJ3E56	1	[{"added": {}}]	26	1
1834	2026-02-25 14:19:03.064073-03	56	Messias A. Silva	1	[{"added": {}}]	20	1
1835	2026-02-25 14:19:29.267253-03	1036	1036 - (2026-02-25)-(IPC)-(Plástico)-(None)	1	[{"added": {}}]	22	1
1836	2026-02-25 14:35:05.396574-03	1035	1035 - (2026-02-25)-(Intertek)-(Misto)-(5390)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1837	2026-02-25 14:36:50.949318-03	1035	1035 - (2026-02-25)-(Intertek)-(Misto)-(4890)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1838	2026-02-25 15:48:29.306216-03	1037	1037 - (2026-02-25)-(Geominas)-(Madeira)-(9880)	1	[{"added": {}}]	22	1
1839	2026-02-25 15:50:52.282936-03	1036	1036 - (2026-02-25)-(IPC)-(Plástico)-(9550)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
1840	2026-02-25 15:51:07.109126-03	1036	1036 - (2026-02-25)-(IPC)-(Plástico)-(9550)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
1841	2026-02-25 16:03:48.725828-03	1037	1037 - (2026-02-25)-(Geominas)-(Madeira)-(380)	2	[{"changed": {"fields": ["Tara", "Os"]}}]	22	1
1844	2026-02-25 16:27:16.164419-03	1038	1038 - (2026-02-25)-(IPC)-(Plástico)-(None)	1	[{"added": {}}]	22	1
1845	2026-02-25 16:33:25.612151-03	1039	1039 - (2026-02-25)-(Auto Posto Vale Verde Filial)-(Misto de CSAO)-(2080)	1	[{"added": {}}]	22	1
1846	2026-02-25 17:27:33.41186-03	1040	1040 - (2026-02-25)-(Geosol)-(Misto)-(14730)	1	[{"added": {}}]	22	1
1847	2026-02-25 17:31:49.459914-03	1038	1038 - (2026-02-25)-(IPC)-(Plástico)-(10060)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
1848	2026-02-25 17:34:25.188998-03	1038	1038 - (2026-02-25)-(IPC)-(Plástico)-(10060)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
1849	2026-02-26 08:22:25.105197-03	1040	1040 - (2026-02-25)-(Geosol)-(Misto)-(1520)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1850	2026-02-26 09:27:52.155995-03	1041	1041 - (2026-02-26)-(Litucera)-(Misto)-(13510)	1	[{"added": {}}]	22	1
1851	2026-02-26 09:32:41.326863-03	1042	1042 - (2026-02-26)-(OZ - Pedra Branca)-(Misto de Perigosos)-(1390)	1	[{"added": {}}]	22	1
1852	2026-02-26 09:53:37.084256-03	58	Rodrigo de Jesus	1	[{"added": {}}]	20	1
1853	2026-02-26 09:54:05.367892-03	51	arj3f53	1	[{"added": {}}]	26	1
1854	2026-02-26 09:54:57.861641-03	51	ARJ3F53	2	[{"changed": {"fields": ["Placa"]}}]	26	1
1855	2026-02-26 09:55:53.235261-03	1043	1043 - (2026-02-26)-(IPC)-(Papelão)-(None)	1	[{"added": {}}]	22	1
1856	2026-02-26 10:06:19.871205-03	1040	1040 - (2026-02-25)-(Geosol)-(Misto)-(1340)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1857	2026-02-26 11:02:53.861755-03	1044	1044 - (2026-02-26)-(Canopus Veículos)-(Misto)-(470)	1	[{"added": {}}]	22	1
1858	2026-02-26 12:05:08.993215-03	1043	1043 - (2026-02-26)-(IPC)-(Papelão)-(25920)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
1859	2026-02-26 14:15:54.161678-03	1045	1045 - (2026-02-26)-(Sandvik)-(Misto de CSAO)-(4340)	1	[{"added": {}}]	22	1
1860	2026-02-26 14:41:17.277338-03	1046	1046 - (2026-02-26)-(Vale - Mina de Carajás)-(Plástico)-(2190)	1	[{"added": {}}]	22	1
1861	2026-02-26 15:06:21.051444-03	1023	1023 - (2026-02-23)-(Sotreq - Canaã)-(Madeira)-(1100)	2	[{"changed": {"fields": ["Placa"]}}]	22	1
1862	2026-02-26 15:07:58.232962-03	1047	1047 - (2026-02-04)-(Vale - Salobo)-(Misto)-(140)	1	[{"added": {}}]	22	1
1863	2026-02-26 15:08:20.737312-03	1047	1047 - (2026-02-04)-(Vale - Salobo)-(Misto)-(140)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
1864	2026-02-26 15:12:19.764173-03	1048	1048 - (2026-02-26)-(Sandvik)-(Misto de CSAO)-(None)	1	[{"added": {}}]	22	1
1865	2026-02-26 17:23:22.192393-03	59	Ageu F. Alves	1	[{"added": {}}]	20	1
1866	2026-02-26 17:24:12.018525-03	1049	1049 - (2026-02-26)-(Vale - Serra Leste)-(Papel e Papelão)-(19030)	1	[{"added": {}}]	22	1
1867	2026-02-26 17:26:51.65376-03	1049	1049 - (2026-02-26)-(Vale - Serra Leste)-(Papel e Papelão)-(640)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1868	2026-02-26 17:45:20.953798-03	1048	1048 - (2026-02-26)-(Sandvik)-(Misto de CSAO)-(1820)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
1869	2026-02-26 18:11:34.66993-03	1050	1050 - (2026-02-26)-(KGR - Base Matriz)-(Madeira)-(510)	1	[{"added": {}}]	22	1
1870	2026-02-27 10:24:05.863602-03	1051	1051 - (2026-02-27)-(Vale - Mina de Carajás)-(Plástico)-(2310)	1	[{"added": {}}]	22	1
1871	2026-02-27 15:00:38.626788-03	1052	1052 - (2026-02-27)-(Aena)-(Misto)-(580)	1	[{"added": {}}]	22	1
1872	2026-03-02 08:56:32.381804-03	1053	1053 - (2026-03-02)-(Vale - Mina de Carajás)-(Plástico)-(2730)	1	[{"added": {}}]	22	1
1873	2026-03-02 08:57:45.190414-03	1053	1053 - (2026-02-27)-(Vale - Mina de Carajás)-(Plástico)-(2730)	2	[{"changed": {"fields": ["Data"]}}]	22	1
1874	2026-03-02 16:26:25.729518-03	1054	1054 - (2026-03-02)-(Tasa Lubrificantes)-(Óleo)-(None)	1	[{"added": {}}]	22	1
1875	2026-03-02 16:28:43.174033-03	1055	1055 - (2026-03-02)-(Sandvik)-(Misto de Perigosos)-(2600)	1	[{"added": {}}]	22	1
1876	2026-03-02 16:49:06.814134-03	1054	1054 - (2026-03-02)-(Tasa Lubrificantes)-(Óleo)-(5290)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
1877	2026-03-03 09:27:31.743331-03	1056	1056 - (2026-03-03)-(Traterra)-(Misto de Perigosos)-(360)	1	[{"added": {}}]	22	1
1878	2026-03-03 16:12:54.413926-03	1057	1057 - (2026-03-03)-(Vale - Mina de Carajás)-(Papel e Papelão)-(2930)	1	[{"added": {}}]	22	1
1879	2026-03-04 08:41:15.330271-03	1058	1058 - (2026-03-04)-(OZ - Antas Norte)-(Misto)-(1130)	1	[{"added": {}}]	22	1
1880	2026-03-04 11:39:44.116334-03	1059	1059 - (2026-03-04)-(Condomínio Nova Vida)-(Misto)-(16100)	1	[{"added": {}}]	22	1
1881	2026-03-04 17:06:48.477138-03	1059	1059 - (2026-03-04)-(Condomínio Nova Vida)-(Misto)-(990)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1882	2026-03-05 14:52:32.831492-03	1060	1060 - (2026-03-05)-(Aena)-(Pneu)-(900)	1	[{"added": {}}]	22	1
1883	2026-03-05 14:58:25.488838-03	1061	1061 - (2026-03-05)-(Esco)-(Madeira)-(860)	1	[{"added": {}}]	22	1
1884	2026-03-05 15:01:46.361105-03	70	AC Parceria e Terraplanagem	1	[{"added": {}}]	19	1
1885	2026-03-05 15:04:51.578947-03	1062	1062 - (2026-03-05)-(AC Parceria e Terraplanagem)-(Misto de Perigosos)-(1420)	1	[{"added": {}}]	22	1
1886	2026-03-05 16:05:24.158982-03	1063	1063 - (2026-03-05)-(Plangecon)-(Misto de Perigosos)-(710)	1	[{"added": {}}]	22	1
1887	2026-03-05 16:22:11.488767-03	106	2026-03-05 - PRZ3D34 - 13790 Kg	1	[{"added": {}}]	24	1
1888	2026-03-05 16:24:52.307131-03	1064	1064 - (2026-03-05)-(Vale - Mina de Carajás)-(Papel e Papelão)-(21820)	1	[{"added": {}}]	22	1
1889	2026-03-05 16:27:47.971525-03	71	Dionata Cristiano Guarda	1	[{"added": {}}]	19	1
1890	2026-03-05 16:29:08.32182-03	36	Composto Orgânico	1	[{"added": {}}]	23	1
1891	2026-03-05 16:29:25.339962-03	1065	1065 - (2026-03-05)-(Dionata Cristiano Guarda)-(Composto Orgânico)-(None)	1	[{"added": {}}]	22	1
1892	2026-03-05 16:33:16.430724-03	1064	1064 - (2026-03-05)-(Vale - Mina de Carajás)-(Papel e Papelão)-(2020)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1893	2026-03-05 16:43:35.120374-03	1065	1065 - (2026-03-05)-(Dionata Cristiano Guarda)-(Composto Orgânico)-(14360)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
1894	2026-03-05 16:46:14.576261-03	1065	1065 - (2026-03-05)-(Dionata Cristiano Guarda)-(Composto Orgânico)-(14360)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
1895	2026-03-05 16:52:36.706087-03	1065	1065 - (2026-03-05)-(Dionata Cristiano Guarda)-(Composto Orgânico)-(15990)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
1896	2026-03-05 17:17:39.626238-03	1066	1066 - (2026-03-05)-(Dionata Cristiano Guarda)-(Composto Orgânico)-(None)	1	[{"added": {}}]	22	1
1897	2026-03-05 17:17:51.145797-03	1065	1065 - (2026-03-05)-(Dionata Cristiano Guarda)-(Composto Orgânico)-(15990)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
1898	2026-03-05 17:23:35.254463-03	1066	1066 - (2026-03-05)-(Dionata Cristiano Guarda)-(Composto Orgânico)-(13090)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
1899	2026-03-05 17:24:32.968818-03	1066	1066 - (2026-03-05)-(Dionata Cristiano Guarda)-(Composto Orgânico)-(13090)	2	[]	22	1
1900	2026-03-05 17:39:33.041568-03	1066	1066 - (2026-03-05)-(Dionata Cristiano Guarda)-(Composto Orgânico)-(13490)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
1901	2026-03-05 17:39:48.325883-03	1066	1066 - (2026-03-05)-(Dionata Cristiano Guarda)-(Composto Orgânico)-(13490)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
1902	2026-03-05 17:45:27.128427-03	1067	1067 - (2026-03-05)-(Dionata Cristiano Guarda)-(Composto Orgânico)-(29430)	1	[{"added": {}}]	22	1
1903	2026-03-05 17:45:50.582091-03	1067	1067 - (2026-03-05)-(Dionata Cristiano Guarda)-(Composto Orgânico)-(29430)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
1904	2026-03-06 09:09:11.874023-03	1068	1068 - (2026-03-06)-(Canopus Veículos)-(Misto)-(12960)	1	[{"added": {}}]	22	1
1905	2026-03-06 09:14:27.462831-03	1069	1069 - (2026-03-06)-(Sotreq - Parauapebas)-(Madeira)-(16030)	1	[{"added": {}}]	22	1
1906	2026-03-06 09:17:41.385378-03	1068	1068 - (2026-03-06)-(Canopus Veículos)-(Misto)-(350)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1907	2026-03-06 09:32:45.757712-03	1069	1069 - (2026-03-06)-(Sotreq - Parauapebas)-(Madeira)-(2620)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1908	2026-03-06 09:43:08.592322-03	1070	1070 - (2026-03-06)-(Friboi Frigorifico JBS)-(Cavaco)-(47400)	1	[{"added": {}}]	22	1
1909	2026-03-06 09:43:22.761882-03	1070	1070 - (2026-03-06)-(Friboi Frigorifico JBS)-(Cavaco)-(26210)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1910	2026-03-06 10:23:46.76247-03	1071	1071 - (2026-03-06)-(Epiroc)-(Plástico)-(14060)	1	[{"added": {}}]	22	1
1911	2026-03-06 10:29:14.404734-03	1072	1072 - (2026-03-06)-(Epiroc)-(Papelão)-(14060)	1	[{"added": {}}]	22	1
1912	2026-03-06 10:29:20.851827-03	1072	1072 - (2026-03-06)-(Epiroc)-(Papelão)-(0)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
1913	2026-03-06 10:33:13.605033-03	1071	1071 - (2026-03-06)-(Epiroc)-(Plástico)-(720)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1914	2026-03-06 10:38:13.154714-03	1072	1072 - (2026-03-06)-(Epiroc)-(Papelão)-(13340)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
1915	2026-03-06 11:05:15.666581-03	1072	1072 - (2026-03-06)-(Epiroc)-(Papelão)-(200)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1916	2026-03-06 14:15:14.506035-03	1073	1073 - (2026-03-06)-(Geosol)-(Misto)-(14120)	1	[{"added": {}}]	22	1
1917	2026-03-06 14:16:27.07548-03	1074	1074 - (2026-03-06)-(Geosol)-(Misto de Perigosos)-(500)	1	[{"added": {}}]	22	1
1918	2026-03-06 14:41:37.097949-03	1073	1073 - (2026-03-06)-(Geosol)-(Misto)-(1140)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1919	2026-03-06 16:38:17.89348-03	1075	1075 - (2026-03-06)-(Cerâmica Carajás)-(Cavaco)-(46660)	1	[{"added": {}}]	22	1
1920	2026-03-06 16:38:35.415904-03	1075	1075 - (2026-03-06)-(Cerâmica Carajás)-(Cavaco)-(25150)	2	[{"changed": {"fields": ["Tara", "Respons\\u00e1vel"]}}]	22	1
1921	2026-03-09 08:26:39.573181-03	1076	1076 - (2026-03-09)-(Vale - Mina de Carajás)-(Plástico)-(2290)	1	[{"added": {}}]	22	1
1922	2026-03-09 08:41:45.671301-03	1077	1077 - (2026-03-09)-(Vale - Mina de Carajás)-(Papel e Papelão)-(19950)	1	[{"added": {}}]	22	1
1923	2026-03-09 09:08:36.367673-03	1077	1077 - (2026-03-09)-(Vale - Mina de Carajás)-(Papel e Papelão)-(2400)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1924	2026-03-09 09:50:44.794069-03	1069	1069 - (2026-03-06)-(Sotreq - Parauapebas)-(Madeira)-(2620)	2	[{"changed": {"fields": ["Os"]}}]	22	1
1925	2026-03-09 14:13:55.081759-03	72	Auto Posto Cidade Jardim	1	[{"added": {}}]	19	1
1926	2026-03-09 14:14:08.581528-03	72	Posto Cidade Jardim	2	[{"changed": {"fields": ["Nome fantasia"]}}]	19	1
1927	2026-03-09 14:15:02.476664-03	1078	1078 - (2026-03-09)-(Posto Cidade Jardim)-(Misto de CSAO)-(830)	1	[{"added": {}}]	22	1
1928	2026-03-09 15:16:05.061952-03	1079	1079 - (2026-03-09)-(Vale - Mina de Carajás)-(Plástico)-(1020)	1	[{"added": {}}]	22	1
1929	2026-03-09 15:25:38.88212-03	1080	1080 - (2026-03-09)-(Vale - Serra Leste)-(Papel e Papelão)-(17400)	1	[{"added": {}}]	22	1
1930	2026-03-09 15:43:03.242094-03	1080	1080 - (2026-03-09)-(Vale - Serra Leste)-(Papel e Papelão)-(1780)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1931	2026-03-09 17:13:15.044936-03	1081	1081 - (2026-03-09)-(Plangecon)-(Madeira)-(12810)	1	[{"added": {}}]	22	1
1932	2026-03-09 17:16:13.978497-03	1081	1081 - (2026-03-09)-(Plangecon)-(Madeira)-(420)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1933	2026-03-10 14:33:58.324056-03	1082	1082 - (2026-03-10)-(Vale - Mina de Carajás)-(Plástico)-(1620)	1	[{"added": {}}]	22	1
1934	2026-03-10 15:16:55.30211-03	1083	1083 - (2026-03-10)-(Rip)-(Misto)-(510)	1	[{"added": {}}]	22	1
1935	2026-03-10 16:29:11.262973-03	1084	1084 - (2026-03-10)-(FLSmidth)-(Plástico)-(160)	1	[{"added": {}}]	22	1
1936	2026-03-10 16:32:52.141914-03	1085	1085 - (2026-03-10)-(FLSmidth)-(Madeira)-(13720)	1	[{"added": {}}]	22	1
1937	2026-03-10 16:58:32.973424-03	1085	1085 - (2026-03-10)-(FLSmidth)-(Madeira)-(500)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1938	2026-03-11 10:04:44.719328-03	1086	1086 - (2026-03-11)-(Rip)-(Misto)-(510)	1	[{"added": {}}]	22	1
1939	2026-03-11 10:13:18.402944-03	1087	1087 - (2026-03-11)-(Condomínio Nova Vida)-(Misto)-(900)	1	[{"added": {}}]	22	1
1940	2026-03-11 11:04:41.451542-03	1088	1088 - (2026-03-11)-(Civil Master)-(Misto)-(1340)	1	[{"added": {}}]	22	1
1941	2026-03-11 11:16:18.51892-03	1089	1089 - (2026-03-11)-(Civil Master)-(Misto)-(14690)	1	[{"added": {}}]	22	1
1942	2026-03-11 11:31:39.033489-03	1089	1089 - (2026-03-11)-(Civil Master)-(Misto)-(1910)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1943	2026-03-11 14:06:33.18827-03	1090	1090 - (2026-03-11)-(Geosol)-(Misto de CSAO)-(2940)	1	[{"added": {}}]	22	1
1944	2026-03-11 15:37:28.816374-03	1091	1091 - (2026-03-11)-(FLSmidth)-(Papelão)-(160)	1	[{"added": {}}]	22	1
1945	2026-03-11 15:39:12.17422-03	1092	1092 - (2026-03-11)-(FLSmidth)-(Misto)-(310)	1	[{"added": {}}]	22	1
1946	2026-03-12 11:28:55.683241-03	60	Lindon	1	[{"added": {}}]	20	1
1947	2026-03-12 11:29:42.633148-03	1093	1093 - (2026-03-12)-(Sandvik)-(Sucata Metálica Ferrosa)-(20130)	1	[{"added": {}}]	22	1
1948	2026-03-12 11:31:25.787594-03	1093	1093 - (2026-03-12)-(Sandvik)-(Sucata Metálica Ferrosa)-(20130)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
1949	2026-03-12 15:06:10.117626-03	1094	1094 - (2026-03-12)-(Partage Shopping)-(Papelão)-(14640)	1	[{"added": {}}]	22	1
1950	2026-03-12 15:08:32.864321-03	1094	1094 - (2026-03-12)-(Partage Shopping)-(Papelão)-(2110)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1951	2026-03-12 15:22:03.800719-03	1095	1095 - (2026-03-12)-(Sandvik)-(Sucata Metálica Ferrosa)-(17790)	1	[{"added": {}}]	22	1
1952	2026-03-12 16:05:27.900198-03	1095	1095 - (2026-03-12)-(Sandvik)-(Sucata Metálica Ferrosa)-(17790)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
1953	2026-03-13 09:48:46.058356-03	1096	1096 - (2026-03-12)-(Sotreq - Parauapebas)-(Madeira)-(15930)	1	[{"added": {}}]	22	1
1954	2026-03-13 09:49:58.870885-03	1096	1096 - (2026-03-12)-(Sotreq - Parauapebas)-(Madeira)-(1840)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1955	2026-03-13 09:58:42.388286-03	1097	1097 - (2026-03-12)-(OZ - Pedra Branca)-(Sucata Metálica Ferrosa)-(15410)	1	[{"added": {}}]	22	1
1956	2026-03-13 09:58:48.335288-03	1097	1097 - (2026-03-12)-(OZ - Pedra Branca)-(Sucata de Cobre)-(15410)	2	[{"changed": {"fields": ["Res\\u00edduo", "Entrada"]}}]	22	1
1957	2026-03-13 10:00:34.319766-03	1098	1098 - (2026-03-13)-(Sotreq - Canaã)-(Misto)-(200)	1	[{"added": {}}]	22	1
1958	2026-03-13 10:01:09.549407-03	1099	1099 - (2026-03-13)-(Vale - Mina de Carajás)-(Plástico)-(2230)	1	[{"added": {}}]	22	1
1959	2026-03-13 10:03:23.681279-03	1100	1100 - (2026-03-13)-(Sotreq - Canaã)-(Madeira)-(5780)	1	[{"added": {}}]	22	1
1960	2026-03-13 10:08:41.144529-03	1101	1101 - (2026-03-13)-(Sotreq - Canaã)-(Papelão)-(640)	1	[{"added": {}}]	22	1
1961	2026-03-13 10:09:42.496307-03	1101	1101 - (2026-03-13)-(Sotreq - Canaã)-(Papelão)-(544)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1962	2026-03-13 10:23:31.26181-03	1102	1102 - (2026-03-13)-(VIX Ambiental)-(Misto de Perigosos)-(14900)	1	[{"added": {}}]	22	1
1963	2026-03-13 10:24:01.955322-03	1025	1025 - (2026-03-13)-(VIX Ambiental)-(Misto de Perigosos)-(None)	2	[{"changed": {"fields": ["Data", "Motorista", "Placa", "Pb", "Tara"]}}]	22	1
1964	2026-03-13 10:47:58.963037-03	1025	1025 - (2026-03-13)-(VIX Ambiental)-(Misto de Perigosos)-(14550)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
1965	2026-03-13 11:36:50.103072-03	1100	1100 - (2026-03-13)-(Sotreq - Canaã)-(Madeira)-(610)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1966	2026-03-13 15:16:43.298585-03	1103	1103 - (2026-03-13)-(Litucera)-(Misto)-(14000)	1	[{"added": {}}]	22	1
1967	2026-03-13 15:37:03.520687-03	1104	1104 - (2026-03-13)-(Sandvik)-(Sucata Metálica Ferrosa)-(34080)	1	[{"added": {}}]	22	1
1968	2026-03-13 15:38:16.651151-03	1105	1105 - (2026-03-13)-(Vale - Mina de Carajás)-(Plástico)-(20650)	1	[{"added": {}}]	22	1
1969	2026-03-13 15:48:21.007387-03	1104	1104 - (2026-03-13)-(Sandvik)-(Sucata Metálica Ferrosa)-(19280)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1970	2026-03-13 15:50:26.155866-03	1104	1104 - (2026-03-13)-(Sandvik)-(Sucata Metálica Ferrosa)-(19280)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
1971	2026-03-13 15:51:58.727634-03	1105	1105 - (2026-03-13)-(Vale - Mina de Carajás)-(Plástico)-(1230)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1972	2026-03-16 14:18:22.697429-03	1106	1106 - (2026-03-16)-(Aena)-(Misto)-(720)	1	[{"added": {}}]	22	1
1973	2026-03-16 14:48:14.12029-03	1107	1107 - (2026-03-16)-(Sandvik)-(Sucata Metálica Ferrosa)-(33410)	1	[{"added": {}}]	22	1
1974	2026-03-16 16:49:02.502695-03	52	SNI0G27	1	[{"added": {}}]	26	1
1975	2026-03-16 16:59:50.440358-03	1108	1108 - (2026-03-16)-(Vale - Mina de Carajás)-(Papel e Papelão)-(3560)	1	[{"added": {}}]	22	1
1976	2026-03-16 17:02:23.827355-03	1109	1109 - (2026-03-16)-(OZ - Antas Norte)-(Misto)-(13540)	1	[{"added": {}}]	22	1
1977	2026-03-16 17:03:05.139438-03	1110	1110 - (2026-03-16)-(Vale - Mina de Carajás)-(Plástico)-(2610)	1	[{"added": {}}]	22	1
1978	2026-03-16 17:04:00.077444-03	1107	1107 - (2026-03-16)-(Sandvik)-(Sucata Metálica Ferrosa)-(19670)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1979	2026-03-16 17:20:55.70512-03	1109	1109 - (2026-03-16)-(OZ - Antas Norte)-(Misto)-(540)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1980	2026-03-16 17:33:00.553093-03	1111	1111 - (2026-03-16)-(Sandvik)-(Sucata Metálica Ferrosa)-(32940)	1	[{"added": {}}]	22	1
1981	2026-03-17 08:26:51.423502-03	61	Elionai	1	[{"added": {}}]	20	1
1982	2026-03-17 08:27:28.163339-03	53	OJK9I55	1	[{"added": {}}]	26	1
1983	2026-03-17 08:28:00.332168-03	1112	1112 - (2026-03-17)-(Sandvik)-(Sucata Metálica Ferrosa)-(6780)	1	[{"added": {}}]	22	1
1984	2026-03-17 08:28:45.546811-03	1111	1111 - (2026-03-16)-(Sandvik)-(Sucata Metálica Ferrosa)-(18850)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1985	2026-03-17 08:29:01.386563-03	1112	1112 - (2026-03-16)-(Sandvik)-(Sucata Metálica Ferrosa)-(6780)	2	[{"changed": {"fields": ["Data"]}}]	22	1
1986	2026-03-17 10:56:10.715259-03	1113	1113 - (2026-03-17)-(Intertek)-(Misto)-(18620)	1	[{"added": {}}]	22	1
1987	2026-03-17 11:05:34.116999-03	1114	1114 - (2026-03-17)-(Condomínio Nova Vida)-(Misto)-(13800)	1	[{"added": {}}]	22	1
1988	2026-03-17 14:19:11.198434-03	1114	1114 - (2026-03-17)-(Condomínio Nova Vida)-(Misto)-(1250)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1989	2026-03-17 15:41:29.963249-03	1115	1115 - (2026-03-17)-(PA PME Gabinete do Comando Geral)-(Misto)-(470)	1	[{"added": {}}]	22	1
1990	2026-03-17 16:12:45.240181-03	1116	1116 - (2026-03-17)-(Plangecon)-(Papelão)-(140)	1	[{"added": {}}]	22	1
1991	2026-03-17 16:14:30.626541-03	1117	1117 - (2026-03-17)-(Plangecon)-(Plástico)-(12910)	1	[{"added": {}}]	22	1
1992	2026-03-17 16:20:27.836953-03	1117	1117 - (2026-03-17)-(Plangecon)-(Plástico)-(140)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
1993	2026-03-18 10:11:19.856733-03	1118	1118 - (2026-03-18)-(Epiroc)-(Papelão)-(180)	1	[{"added": {}}]	22	1
1994	2026-03-18 10:16:37.037605-03	1119	1119 - (2026-03-18)-(Canopus Veículos)-(Misto)-(360)	1	[{"added": {}}]	22	1
1995	2026-03-18 10:22:00.230169-03	1118	1118 - (2026-03-18)-(Epiroc)-(Papelão)-(180)	2	[{"changed": {"fields": ["Os"]}}]	22	1
1996	2026-03-18 10:22:22.056355-03	1119	1119 - (2026-03-18)-(Canopus Veículos)-(Misto)-(360)	2	[{"changed": {"fields": ["Os"]}}]	22	1
1997	2026-03-18 10:28:09.160865-03	1120	1120 - (2026-03-18)-(Vale - Mina de Carajás)-(Plástico)-(800)	1	[{"added": {}}]	22	1
1998	2026-03-18 15:40:48.569629-03	1121	1121 - (2026-03-18)-(Sandvik)-(Madeira)-(720)	1	[{"added": {}}]	22	1
1999	2026-03-18 15:41:48.579679-03	1122	1122 - (2026-03-18)-(Sandvik)-(Papelão)-(200)	1	[{"added": {}}]	22	1
2000	2026-03-19 10:09:16.565248-03	1123	1123 - (2026-03-18)-(Sotreq - Parauapebas)-(Madeira)-(2670)	1	[{"added": {}}]	22	1
2001	2026-03-19 11:14:10.53073-03	62	Edmilson de Mattos	1	[{"added": {}}]	20	1
2002	2026-03-19 11:14:51.266151-03	54	ISJ7E93	1	[{"added": {}}]	26	1
2003	2026-03-19 11:15:42.743015-03	1124	1124 - (2026-03-19)-(IPC)-(Papelão)-(None)	1	[{"added": {}}]	22	1
2004	2026-03-19 11:19:22.674737-03	1124	1124 - (2026-03-19)-(IPC)-(Papelão)-(None)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
2005	2026-03-19 11:20:43.030471-03	1125	1125 - (2026-03-19)-(Geominas)-(Misto de Perigosos)-(540)	1	[{"added": {}}]	22	1
2006	2026-03-19 11:41:38.622075-03	1126	1126 - (2026-03-19)-(FLSmidth)-(Misto de Perigosos)-(1140)	1	[{"added": {}}]	22	1
2007	2026-03-19 11:50:42.284746-03	1124	1124 - (2026-03-19)-(IPC)-(Papelão)-(27490)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2008	2026-03-19 14:14:41.504617-03	1127	1127 - (2026-03-19)-(Vale - Mina de Carajás)-(Plástico)-(25920)	1	[{"added": {}}]	22	1
2009	2026-03-19 15:04:21.590282-03	1127	1127 - (2026-03-19)-(Vale - Mina de Carajás)-(Plástico)-(5980)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2010	2026-03-19 17:39:00.091663-03	1128	1128 - (2026-03-19)-(Geosol)-(Misto de Perigosos)-(8690)	1	[{"added": {}}]	22	1
2011	2026-03-20 08:14:18.611998-03	1128	1128 - (2026-03-19)-(Geosol)-(Misto de Perigosos)-(3200)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2012	2026-03-20 08:18:17.907014-03	1128	1128 - (2026-03-19)-(Geosol)-(Misto de CSAO)-(3200)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
2013	2026-03-20 08:24:41.882419-03	1129	1129 - (2026-03-19)-(Frigol)-(Cinzas)-(9230)	1	[{"added": {}}]	22	1
2014	2026-03-20 08:27:04.305993-03	1130	1130 - (2026-03-19)-(Frigol)-(Misto)-(2160)	1	[{"added": {}}]	22	1
2015	2026-03-20 09:38:14.006105-03	1131	1131 - (2026-03-20)-(Vale - Serra Leste)-(Plástico)-(1850)	1	[{"added": {}}]	22	1
2016	2026-03-20 10:26:52.747159-03	1132	1132 - (2026-03-20)-(Litucera)-(Misto)-(14350)	1	[{"added": {}}]	22	1
2017	2026-03-20 14:17:04.507243-03	1133	1133 - (2026-03-20)-(AC Parceria e Terraplanagem)-(Pneu)-(1540)	1	[{"added": {}}]	22	1
2018	2026-03-20 14:58:46.351417-03	1134	1134 - (2026-03-20)-(Plangecon)-(Misto de Perigosos)-(400)	1	[{"added": {}}]	22	1
2019	2026-03-20 16:38:41.111482-03	1135	1135 - (2026-03-20)-(KGR - Pátio 2)-(Misto)-(1700)	1	[{"added": {}}]	22	1
2020	2026-03-20 16:47:36.223836-03	1136	1136 - (2026-03-20)-(Vale - Mina de Carajás)-(Plástico)-(23890)	1	[{"added": {}}]	22	1
2021	2026-03-20 16:54:31.105325-03	1136	1136 - (2026-03-20)-(Vale - Mina de Carajás)-(Plástico)-(4020)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2022	2026-03-23 09:30:30.669233-03	1137	1137 - (2026-03-23)-(Reuse)-(None)-(None)	1	[{"added": {}}]	22	1
2023	2026-03-23 09:31:00.748122-03	1137	1137 - (2026-03-23)-(Reuse)-(Cavaco)-(None)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
2024	2026-03-23 09:31:14.488388-03	1137	1137 - (2026-03-23)-(Reuse)-(Cavaco)-(0)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2025	2026-03-23 09:31:22.645377-03	1137	1137 - (2026-03-23)-(Reuse)-(Cavaco)-(0)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2026	2026-03-23 09:31:29.748376-03	1137	1137 - (2026-03-23)-(Reuse)-(None)-(0)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
2027	2026-03-23 11:36:06.588749-03	23	QVW5F45	2	[{"changed": {"fields": ["Dono"]}}]	26	1
2028	2026-03-23 14:55:09.080118-03	1137	1137 - (2026-03-23)-(VIX Ambiental)-(Misto de Perigosos)-(9300)	2	[{"changed": {"fields": ["Cliente", "Motorista", "Placa", "Res\\u00edduo", "Pb", "Tara", "Respons\\u00e1vel", "Adi\\u00e7\\u00e3o"]}}]	22	1
2029	2026-03-23 16:42:02.563138-03	55	QVH8F03	1	[{"added": {}}]	26	1
2030	2026-03-23 16:43:50.024515-03	73	Agropecuária Oliveira	1	[{"added": {}}]	19	1
2031	2026-03-23 16:43:54.61567-03	1138	1138 - (2026-03-23)-(Agropecuária Oliveira)-(None)-(45800)	1	[{"added": {}}]	22	1
2032	2026-03-23 16:44:40.174512-03	63	Elielson	1	[{"added": {}}]	20	1
2033	2026-03-23 16:44:46.121071-03	1138	1138 - (2026-03-23)-(Agropecuária Oliveira)-(None)-(45800)	2	[{"changed": {"fields": ["Motorista", "Tara"]}}]	22	1
2034	2026-03-23 16:45:01.760776-03	1138	1138 - (2026-03-23)-(Agropecuária Oliveira)-(Baterias)-(45800)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
2035	2026-03-23 16:45:19.153007-03	1138	1138 - (2026-03-23)-(Agropecuária Oliveira)-(None)-(45800)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
2036	2026-03-23 16:46:15.874667-03	1138	1138 - (2026-03-23)-(Agropecuária Oliveira)-(None)-(45800)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
2037	2026-03-23 17:36:52.6668-03	1138	1138 - (2026-03-23)-(Agropecuária Oliveira)-(None)-(12460)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2038	2026-03-24 09:18:27.472735-03	1139	1139 - (2026-03-24)-(Vale - Mina de Carajás)-(Plástico)-(1380)	1	[{"added": {}}]	22	1
2039	2026-03-24 09:26:46.077908-03	1140	1140 - (2026-03-24)-(OZ - Antas Norte)-(Misto)-(1430)	1	[{"added": {}}]	22	1
2040	2026-03-24 11:37:07.698868-03	1141	1141 - (2026-03-24)-(Intertek)-(Misto)-(4380)	1	[{"added": {}}]	22	1
2041	2026-03-24 11:37:36.850894-03	1113	1113 - (2026-03-17)-(Intertek)-(Misto)-(18620)	3		22	1
2042	2026-03-24 11:40:05.539915-03	1141	1141 - (2026-03-24)-(Intertek)-(Misto)-(4380)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
2043	2026-03-24 11:40:24.156446-03	1141	1141 - (2026-03-24)-(Intertek)-(Misto)-(4380)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
2044	2026-03-24 11:41:15.710102-03	1141	1141 - (2026-03-24)-(Intertek)-(Misto)-(4380)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
2045	2026-03-24 14:36:34.420641-03	1142	1142 - (2026-03-24)-(Vale - Mina de Carajás)-(Papelão)-(4220)	1	[{"added": {}}]	22	1
2046	2026-03-24 15:03:24.280096-03	1143	1143 - (2026-03-24)-(Condomínio Nova Vida)-(Misto)-(13800)	1	[{"added": {}}]	22	1
2047	2026-03-24 15:12:06.883825-03	1143	1143 - (2026-03-24)-(Condomínio Nova Vida)-(Misto)-(1000)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2048	2026-03-24 16:05:26.923464-03	1144	1144 - (2026-03-24)-(Plangecon)-(Misto de Perigosos)-(860)	1	[{"added": {}}]	22	1
2049	2026-03-24 17:09:56.743908-03	1145	1145 - (2026-03-24)-(OZ - Pedra Branca)-(Misto)-(15200)	1	[{"added": {}}]	22	1
2050	2026-03-24 17:14:16.025983-03	64	Adalberto M. Ferreira	1	[{"added": {}}]	20	1
2051	2026-03-24 17:15:13.939162-03	9	Caminhão Garra	1	[{"added": {}}]	27	1
2052	2026-03-24 17:15:17.649715-03	56	JBH1I08	1	[{"added": {}}]	26	1
2053	2026-03-24 17:22:11.466573-03	1147	1147 - (2026-03-24)-(OZ - Pedra Branca)-(Misto)-(3290)	1	[{"added": {}}]	22	1
2054	2026-03-24 17:22:25.291596-03	1145	1145 - (2026-03-24)-(OZ - Pedra Branca)-(Misto)-(15200)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
2055	2026-03-24 17:23:46.790585-03	1148	1148 - (2026-03-24)-(Geominas)-(Misto)-(510)	1	[{"added": {}}]	22	1
2056	2026-03-24 17:31:10.60064-03	1149	1149 - (2026-03-24)-(Litucera)-(Misto)-(11890)	1	[{"added": {}}]	22	1
2057	2026-03-24 17:32:41.78085-03	1149	1149 - (2026-03-24)-(Litucera)-(Misto)-(11890)	2	[{"changed": {"fields": ["Entrada"]}}]	22	1
2058	2026-03-24 17:34:04.325155-03	1149	1149 - (2026-03-24)-(Litucera)-(Misto)-(11890)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
2059	2026-03-25 09:11:34.628186-03	1145	1145 - (2026-03-24)-(OZ - Pedra Branca)-(Misto)-(1790)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2060	2026-03-25 10:27:19.996577-03	1150	1150 - (2026-03-25)-(Vale - Mina de Carajás)-(Plástico)-(29490)	1	[{"added": {}}]	22	1
2061	2026-03-25 10:41:15.899601-03	1150	1150 - (2026-03-25)-(Vale - Mina de Carajás)-(Plástico)-(7920)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2062	2026-03-25 14:42:55.469794-03	1151	1151 - (2026-03-25)-(Esco)-(Madeira)-(350)	1	[{"added": {}}]	22	1
2063	2026-03-25 15:22:51.181585-03	1152	1152 - (2026-03-25)-(Vale - Mina de Carajás)-(Plástico)-(23310)	1	[{"added": {}}]	22	1
2064	2026-03-25 15:24:44.074713-03	1153	1153 - (2026-03-25)-(Aena)-(Misto)-(580)	1	[{"added": {}}]	22	1
2065	2026-03-25 15:37:52.401319-03	1152	1152 - (2026-03-25)-(Vale - Mina de Carajás)-(Plástico)-(3620)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2066	2026-03-25 16:34:28.345815-03	1154	1154 - (2026-03-25)-(CKTR)-(Misto)-(640)	1	[{"added": {}}]	22	1
2067	2026-03-25 18:03:08.345611-03	74	Hita	1	[{"added": {}}]	19	1
2068	2026-03-25 18:03:45.637152-03	1155	1155 - (2026-03-25)-(Hita)-(Madeira)-(610)	1	[{"added": {}}]	22	1
2069	2026-03-25 18:06:31.205596-03	1156	1156 - (2026-03-25)-(Hita)-(Misto)-(290)	1	[{"added": {}}]	22	1
2070	2026-03-26 09:48:35.728016-03	65	Josue Carneiro	1	[{"added": {}}]	20	1
2071	2026-03-26 09:49:07.371966-03	57	AUF7F93	1	[{"added": {}}]	26	1
2072	2026-03-26 09:49:43.092806-03	1157	1157 - (2026-03-26)-(IPC)-(Plástico)-(None)	1	[{"added": {}}]	22	1
2073	2026-03-26 09:54:59.254444-03	1157	1157 - (2026-03-26)-(IPC)-(Plástico)-(4510)	2	[{"changed": {"fields": ["Pb", "Adi\\u00e7\\u00e3o"]}}]	22	1
2074	2026-03-26 11:08:53.222175-03	1158	1158 - (2026-03-26)-(Canopus Veículos)-(Misto)-(390)	1	[{"added": {}}]	22	1
2075	2026-03-26 11:13:28.974926-03	1159	1159 - (2026-03-26)-(KGR - Base Matriz)-(Sucata Metálica Ferrosa)-(780)	1	[{"added": {}}]	22	1
2076	2026-03-26 14:17:49.868391-03	1160	1160 - (2026-03-26)-(Geosol)-(Misto de CSAO)-(3000)	1	[{"added": {}}]	22	1
2135	2026-04-01 17:26:35.425703-03	1194	1194 - (2026-04-01)-(Plangecon)-(Papelão)-(80)	1	[{"added": {}}]	22	1
2077	2026-03-26 14:18:28.36696-03	1160	1160 - (2026-03-26)-(Geosol)-(Misto de CSAO)-(3000)	2	[{"changed": {"fields": ["Os"]}}]	22	1
2078	2026-03-26 14:26:51.133306-03	1161	1161 - (2026-03-26)-(IPC)-(Plástico)-(12910)	1	[{"added": {}}]	22	1
2079	2026-03-26 15:48:32.711296-03	1162	1162 - (2026-03-26)-(Vale - Mina de Carajás)-(Plástico)-(21260)	1	[{"added": {}}]	22	1
2080	2026-03-26 15:54:15.704633-03	1161	1161 - (2026-03-26)-(IPC)-(Plástico)-(12910)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
2081	2026-03-26 16:02:39.120021-03	1162	1162 - (2026-03-26)-(Vale - Mina de Carajás)-(Plástico)-(1690)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2082	2026-03-26 16:07:44.199525-03	1163	1163 - (2026-03-26)-(Sotreq - Parauapebas)-(Madeira)-(15950)	1	[{"added": {}}]	22	1
2083	2026-03-26 17:06:03.9111-03	1164	1164 - (2026-03-26)-(IPC)-(Plástico)-(None)	1	[{"added": {}}]	22	1
2084	2026-03-26 17:13:02.0836-03	1164	1164 - (2026-03-26)-(IPC)-(Plástico)-(3830)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2085	2026-03-26 17:24:35.264299-03	1163	1163 - (2026-03-26)-(Sotreq - Parauapebas)-(Madeira)-(2540)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2086	2026-03-27 09:08:24.765031-03	1165	1165 - (2026-03-27)-(Vale - Mina de Carajás)-(Plástico)-(1910)	1	[{"added": {}}]	22	1
2087	2026-03-27 11:46:06.407645-03	1166	1166 - (2026-03-27)-(Cerâmica Carajás)-(Cavaco)-(23370)	1	[{"added": {}}]	22	1
2088	2026-03-30 08:35:02.472811-03	1167	1167 - (2026-03-30)-(Vale - Mina de Carajás)-(Plástico)-(2630)	1	[{"added": {}}]	22	1
2089	2026-03-30 15:35:37.32525-03	27	Jonathas S. Nunes	2	[{"changed": {"fields": ["Nome", "Abrevia\\u00e7\\u00e3o"]}}]	20	1
2090	2026-03-30 15:37:25.989613-03	1168	1168 - (2026-03-30)-(Sotreq - Canaã)-(Papelão)-(8420)	1	[{"added": {}}]	22	1
2091	2026-03-30 15:39:20.48256-03	1169	1169 - (2026-03-30)-(Vale - Mina de Carajás)-(Plástico)-(3280)	1	[{"added": {}}]	22	1
2092	2026-03-30 17:27:47.368651-03	1170	1170 - (2026-03-30)-(Sotreq - Canaã)-(Plástico)-(110)	1	[{"added": {}}]	22	1
2093	2026-03-30 17:28:50.935125-03	1171	1171 - (2026-03-30)-(Sotreq - Canaã)-(Misto)-(180)	1	[{"added": {}}]	22	1
2094	2026-03-30 17:30:14.084682-03	1172	1172 - (2026-03-30)-(Sotreq - Canaã)-(Madeira)-(510)	1	[{"added": {}}]	22	1
2095	2026-03-31 08:47:59.210665-03	1173	1173 - (2026-03-31)-(Litucera)-(Misto)-(16690)	1	[{"added": {}}]	22	1
2096	2026-03-31 08:48:07.907055-03	1173	1173 - (2026-03-30)-(Litucera)-(Misto)-(16690)	2	[{"changed": {"fields": ["Data"]}}]	22	1
2097	2026-03-31 08:49:03.344042-03	1173	1173 - (2026-03-30)-(Litucera)-(Misto)-(16690)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
2098	2026-03-31 08:54:13.712162-03	1174	1174 - (2026-03-31)-(Vale - Mina de Carajás)-(Papel e Papelão)-(21150)	1	[{"added": {}}]	22	1
2099	2026-03-31 09:16:50.348167-03	1174	1174 - (2026-03-31)-(Vale - Mina de Carajás)-(Papel e Papelão)-(3600)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2100	2026-03-31 09:37:02.623557-03	1174	1174 - (2026-03-31)-(Vale - Mina de Carajás)-(Papel e Papelão)-(3600)	2	[{"changed": {"fields": ["Motorista"]}}]	22	1
2101	2026-03-31 09:37:28.235833-03	58	UJM9G12	1	[{"added": {}}]	26	1
2102	2026-03-31 09:38:01.557235-03	1175	1175 - (2026-03-31)-(Vale - Mina de Carajás)-(Papel e Papelão)-(2660)	1	[{"added": {}}]	22	1
2103	2026-03-31 09:46:07.82747-03	1168	1168 - (2026-03-30)-(Sotreq - Canaã)-(Papelão)-(466)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2104	2026-03-31 09:46:34.237126-03	1168	1168 - (2026-03-30)-(Sotreq - Canaã)-(Papelão)-(466)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
2105	2026-03-31 10:20:29.231251-03	66	Antonio A. S. Alberto	1	[{"added": {}}]	20	1
2106	2026-03-31 10:21:07.347159-03	59	OON4D23	1	[{"added": {}}]	26	1
2107	2026-03-31 10:22:01.599544-03	1176	1176 - (2026-03-31)-(IPC)-(Plástico)-(None)	1	[{"added": {}}]	22	1
2108	2026-03-31 11:24:23.597655-03	1177	1177 - (2026-03-31)-(Sandvik)-(Madeira)-(470)	1	[{"added": {}}]	22	1
2109	2026-03-31 11:32:01.580589-03	1178	1178 - (2026-03-31)-(Sandvik)-(Misto de Perigosos)-(1450)	1	[{"added": {}}]	22	1
2110	2026-03-31 12:03:31.795655-03	1176	1176 - (2026-03-31)-(IPC)-(Plástico)-(7720)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2111	2026-03-31 14:30:59.182393-03	1179	1179 - (2026-03-31)-(Condomínio Nova Vida)-(Misto)-(13480)	1	[{"added": {}}]	22	1
2112	2026-03-31 14:31:38.155336-03	1180	1180 - (2026-03-31)-(Vale - Mina de Carajás)-(Plástico)-(6860)	1	[{"added": {}}]	22	1
2113	2026-03-31 15:21:40.118295-03	1173	1173 - (2026-03-31)-(Litucera)-(Misto)-(14650)	2	[{"changed": {"fields": ["Data", "Motorista", "Pb", "Adi\\u00e7\\u00e3o"]}}]	22	1
2114	2026-03-31 15:24:40.655401-03	1132	1132 - (2026-03-20)-(Litucera)-(Misto)-(14350)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
2115	2026-03-31 15:28:06.651466-03	1181	1181 - (2026-03-31)-(IPC)-(Plástico)-(None)	1	[{"added": {}}]	22	1
2116	2026-03-31 16:03:03.597429-03	1181	1181 - (2026-03-31)-(IPC)-(Plástico)-(8660)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2117	2026-03-31 16:55:38.497615-03	1182	1182 - (2026-03-31)-(Sotreq - Parauapebas)-(Madeira)-(2220)	1	[{"added": {}}]	22	1
2118	2026-03-31 16:55:51.178971-03	1179	1179 - (2026-03-31)-(Condomínio Nova Vida)-(Misto)-(13480)	2	[{"changed": {"fields": ["Os"]}}]	22	1
2119	2026-03-31 17:01:54.243547-03	1183	1183 - (2026-03-31)-(OZ - Antas Norte)-(Misto)-(380)	1	[{"added": {}}]	22	1
2120	2026-03-31 17:06:07.315626-03	1184	1184 - (2026-03-31)-(Vale - Mina de Carajás)-(Papel e Papelão)-(2580)	1	[{"added": {}}]	22	1
2121	2026-03-31 17:08:24.946215-03	1185	1185 - (2026-03-31)-(OZ - Antas Norte)-(Papelão)-(330)	1	[{"added": {}}]	22	1
2122	2026-03-31 17:14:10.539826-03	1179	1179 - (2026-03-31)-(Condomínio Nova Vida)-(Misto)-(1180)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2123	2026-04-01 09:35:24.702511-03	1186	1186 - (2026-04-01)-(Friboi Frigorifico JBS)-(Cavaco)-(21420)	1	[{"added": {}}]	22	1
2124	2026-04-01 09:41:47.971015-03	67	Elenilson L. Santos	1	[{"added": {}}]	20	1
2125	2026-04-01 09:42:07.563761-03	1187	1187 - (2026-04-01)-(Vale - Mina de Carajás)-(Papelão)-(3140)	1	[{"added": {}}]	22	1
2126	2026-04-01 11:48:00.042748-03	1188	1188 - (2026-04-01)-(IPC)-(Plástico)-(6910)	1	[{"added": {}}]	22	1
2127	2026-04-01 11:50:28.30232-03	1189	1189 - (2026-04-01)-(Sandvik)-(Madeira)-(860)	1	[{"added": {}}]	22	1
2128	2026-04-01 11:50:58.7005-03	1190	1190 - (2026-04-01)-(Sandvik)-(Papelão)-(180)	1	[{"added": {}}]	22	1
2129	2026-04-01 15:30:48.102505-03	1191	1191 - (2026-04-01)-(IPC)-(Plástico)-(None)	1	[{"added": {}}]	22	1
2130	2026-04-01 15:31:53.23622-03	1192	1192 - (2026-04-01)-(Geosol)-(Misto)-(14530)	1	[{"added": {}}]	22	1
2131	2026-04-01 15:32:18.544812-03	1192	1192 - (2026-04-01)-(Geosol)-(Misto)-(14530)	2	[{"changed": {"fields": ["Os", "Entrada"]}}]	22	1
2132	2026-04-01 15:40:23.468047-03	1193	1193 - (2026-04-01)-(Vale - Mina de Carajás)-(Plástico)-(1140)	1	[{"added": {}}]	22	1
2133	2026-04-01 15:56:14.987535-03	1192	1192 - (2026-04-01)-(Geosol)-(Misto)-(1950)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2134	2026-04-01 16:14:26.202328-03	1191	1191 - (2026-04-01)-(IPC)-(Plástico)-(8420)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2136	2026-04-01 17:28:15.276722-03	1195	1195 - (2026-04-01)-(Plangecon)-(Plástico)-(12640)	1	[{"added": {}}]	22	1
2137	2026-04-01 17:44:23.990658-03	1195	1195 - (2026-04-01)-(Plangecon)-(Plástico)-(180)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2138	2026-04-02 09:01:59.300447-03	1196	1196 - (2026-04-02)-(Vale - Serra Leste)-(Papelão)-(17520)	1	[{"added": {}}]	22	1
2139	2026-04-02 09:06:21.102357-03	1197	1197 - (2026-04-02)-(OZ - Pedra Branca)-(Misto de Perigosos)-(9330)	1	[{"added": {}}]	22	1
2140	2026-04-02 09:10:24.64194-03	1196	1196 - (2026-04-02)-(Vale - Serra Leste)-(Papelão)-(2040)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2141	2026-04-02 09:24:43.778289-03	1197	1197 - (2026-04-02)-(OZ - Pedra Branca)-(Misto de Perigosos)-(1840)	2	[{"changed": {"fields": ["Tara", "Os"]}}]	22	1
2142	2026-04-02 09:27:54.47003-03	1198	1198 - (2026-04-02)-(Vale - Mina de Carajás)-(Plástico)-(1710)	1	[{"added": {}}]	22	1
2143	2026-04-02 09:33:43.562021-03	1199	1199 - (2026-04-02)-(Vale - Mina de Carajás)-(Plástico)-(20080)	1	[{"added": {}}]	22	1
2144	2026-04-02 09:42:50.314197-03	1199	1199 - (2026-04-02)-(Vale - Mina de Carajás)-(Plástico)-(2610)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2145	2026-04-02 14:00:07.054986-03	1200	1200 - (2026-04-02)-(Canopus Veículos)-(Misto)-(12440)	1	[{"added": {}}]	22	1
2146	2026-04-02 14:42:12.491299-03	1200	1200 - (2026-04-02)-(Canopus Veículos)-(Misto)-(250)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2147	2026-04-02 18:02:27.047875-03	1201	1201 - (2026-04-02)-(Esco)-(Madeira)-(430)	1	[{"added": {}}]	22	1
2148	2026-04-02 18:04:22.146272-03	1202	1202 - (2026-04-02)-(Partage Shopping)-(Papelão)-(2810)	1	[{"added": {}}]	22	1
2149	2026-04-02 18:06:21.098083-03	1203	1203 - (2026-04-02)-(Energisa)-(Madeira)-(1230)	1	[{"added": {}}]	22	1
2150	2026-04-02 18:07:27.46625-03	1204	1204 - (2026-04-02)-(Epiroc)-(Plástico)-(740)	1	[{"added": {}}]	22	1
2151	2026-04-02 18:08:22.716745-03	1205	1205 - (2026-04-02)-(Epiroc)-(Papelão)-(150)	1	[{"added": {}}]	22	1
2152	2026-04-06 09:56:51.417945-03	75	Projeto Bahia	1	[{"added": {}}]	19	1
2153	2026-04-06 09:57:24.473337-03	1206	1206 - (2026-04-06)-(Projeto Bahia)-(Madeira)-(5510)	1	[{"added": {}}]	22	1
2154	2026-04-06 10:07:40.515329-03	75	Mina Igarape Bahia	2	[{"changed": {"fields": ["Cnpj", "Raz\\u00e3o social", "Nome fantasia"]}}]	19	1
2155	2026-04-06 10:07:48.791574-03	1206	1206 - (2026-04-06)-(Mina Igarape Bahia)-(Madeira)-(5510)	2	[]	22	1
2156	2026-04-06 10:08:13.882465-03	75	Mina Igarapé Bahia	2	[{"changed": {"fields": ["Nome fantasia"]}}]	19	1
2157	2026-04-06 10:08:41.407375-03	75	Vale - Mina Igarapé Bahia	2	[{"changed": {"fields": ["Nome fantasia"]}}]	19	1
2158	2026-04-06 10:19:49.696661-03	1207	1207 - (2026-04-06)-(Vale - Mina de Carajás)-(Plástico)-(2310)	1	[{"added": {}}]	22	1
2159	2026-04-06 10:23:36.537351-03	1208	1208 - (2026-04-06)-(KGR - Base Matriz)-(Madeira)-(12890)	1	[{"added": {}}]	22	1
2160	2026-04-06 10:41:30.621626-03	1208	1208 - (2026-04-06)-(KGR - Base Matriz)-(Madeira)-(410)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2161	2026-04-06 14:14:50.722391-03	68	Andnilson S. Sarafim	1	[{"added": {}}]	20	1
2162	2026-04-06 14:16:29.726552-03	1209	1209 - (2026-04-06)-(Ômega Service)-(Misto de Perigosos)-(6870)	1	[{"added": {}}]	22	1
2163	2026-04-06 14:58:30.69548-03	1209	1209 - (2026-04-06)-(Ômega Service)-(Misto de Perigosos)-(720)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2164	2026-04-06 15:01:53.94877-03	1210	1210 - (2026-04-06)-(Traterra)-(Papelão)-(350)	1	[{"added": {}}]	22	1
2165	2026-04-06 15:02:11.701632-03	1211	1211 - (2026-04-06)-(Traterra)-(Plástico)-(13630)	1	[{"added": {}}]	22	1
2166	2026-04-06 15:04:08.547271-03	1212	1212 - (2026-04-06)-(Intertek)-(Misto de Perigosos)-(860)	1	[{"added": {}}]	22	1
2167	2026-04-06 15:04:22.083232-03	1212	1212 - (2026-04-06)-(Intertek)-(Misto de Perigosos)-(860)	2	[{"changed": {"fields": ["Os"]}}]	22	1
2168	2026-04-06 15:14:00.634526-03	1213	1213 - (2026-04-06)-(Litucera)-(Misto)-(7520)	1	[{"added": {}}]	22	1
2169	2026-04-06 15:33:46.289715-03	1211	1211 - (2026-04-06)-(Traterra)-(Plástico)-(660)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2170	2026-04-07 10:19:16.596718-03	1214	1214 - (2026-04-07)-(Vale - Mina de Carajás)-(Plástico)-(1900)	1	[{"added": {}}]	22	1
2171	2026-04-07 10:19:23.150539-03	1214	1214 - (2026-04-07)-(Vale - Mina de Carajás)-(Plástico)-(1900)	2	[{"changed": {"fields": ["Respons\\u00e1vel", "Entrada"]}}]	22	1
2172	2026-04-07 10:23:14.260573-03	1215	1215 - (2026-04-07)-(Condomínio Nova Vida)-(Misto)-(1100)	1	[{"added": {}}]	22	1
2173	2026-04-07 11:45:02.437034-03	1216	1216 - (2026-04-07)-(Taipy Construções)-(Misto)-(5650)	1	[{"added": {}}]	22	1
2174	2026-04-07 14:21:08.967549-03	107	2026-04-07 - JBH0E45 - 13620 Kg	1	[{"added": {}}]	24	1
2175	2026-04-07 15:37:56.60372-03	107	2026-04-06 - JBH0E45 - 13620 Kg	2	[{"changed": {"fields": ["Data"]}}]	24	1
2176	2026-04-07 15:38:32.614465-03	1216	1216 - (2026-04-07)-(Taipy Construções)-(Misto)-(590)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2177	2026-04-07 15:47:40.799576-03	1216	1216 - (2026-04-07)-(Aena)-(Misto)-(590)	2	[{"changed": {"fields": ["Cliente"]}}]	22	1
2178	2026-04-07 16:25:16.430324-03	1217	1217 - (2026-04-07)-(KGR - Base Matriz)-(Composto Orgânico)-(16400)	1	[{"added": {}}]	22	1
2179	2026-04-07 16:26:02.354047-03	1218	1218 - (2026-04-07)-(KGR - Base Matriz)-(Composto Orgânico)-(14450)	1	[{"added": {}}]	22	1
2180	2026-04-07 16:32:27.295897-03	1219	1219 - (2026-04-07)-(OZ - Pedra Branca)-(Misto)-(17950)	1	[{"added": {}}]	22	1
2181	2026-04-07 16:33:55.163022-03	1220	1220 - (2026-04-07)-(OZ - Pedra Branca)-(Misto)-(17950)	1	[{"added": {}}]	22	1
2182	2026-04-07 16:34:12.604837-03	1220	1220 - (2026-04-07)-(OZ - Pedra Branca)-(Sucata Metálica Ferrosa)-(25590)	2	[{"changed": {"fields": ["Res\\u00edduo", "Pb"]}}]	22	1
2183	2026-04-07 16:35:06.327904-03	1221	1221 - (2026-04-07)-(OZ - Antas Norte)-(Misto)-(13410)	1	[{"added": {}}]	22	1
2184	2026-04-07 16:53:46.505997-03	1219	1219 - (2026-04-07)-(OZ - Pedra Branca)-(Misto)-(4430)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2185	2026-04-07 16:53:52.69122-03	1220	1220 - (2026-04-07)-(OZ - Pedra Branca)-(Sucata Metálica Ferrosa)-(12070)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2186	2026-04-08 08:29:42.790858-03	1222	1222 - (2026-04-08)-(Vale - Mina de Carajás)-(Plástico)-(31260)	1	[{"added": {}}]	22	1
2187	2026-04-08 08:48:01.500092-03	1222	1222 - (2026-04-08)-(Vale - Mina de Carajás)-(Plástico)-(9810)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2188	2026-04-08 08:52:54.745203-03	76	Votorantim	1	[{"added": {}}]	19	1
2189	2026-04-08 08:53:31.057023-03	1223	1223 - (2026-04-08)-(Votorantim)-(Cavaco)-(24510)	1	[{"added": {}}]	22	1
2190	2026-04-08 15:03:18.424639-03	1224	1224 - (2026-04-08)-(KGR - Pátio 2)-(Misto)-(2710)	1	[{"added": {}}]	22	1
2191	2026-04-08 15:08:31.723062-03	1225	1225 - (2026-04-08)-(Geosol)-(Misto de CSAO)-(2990)	1	[{"added": {}}]	22	1
2192	2026-04-08 15:10:28.531206-03	1226	1226 - (2026-04-08)-(Vale - Mina de Carajás)-(Plástico)-(1080)	1	[{"added": {}}]	22	1
2193	2026-04-08 16:20:04.734554-03	1227	1227 - (2026-04-08)-(Reuse)-(Plástico)-(3660)	1	[{"added": {}}]	22	1
2194	2026-04-08 16:32:55.743783-03	1228	1228 - (2026-04-08)-(Geominas)-(Madeira)-(300)	1	[{"added": {}}]	22	1
2195	2026-04-08 18:07:45.519024-03	1229	1229 - (2026-04-08)-(Votorantim)-(Cavaco)-(25340)	1	[{"added": {}}]	22	1
2196	2026-04-09 10:39:46.58969-03	1230	1230 - (2026-04-09)-(Agropecuária Oliveira)-(None)-(8730)	1	[{"added": {}}]	22	1
2197	2026-04-09 10:50:22.516036-03	1231	1231 - (2026-04-09)-(Vale - Mina de Carajás)-(Plástico)-(2230)	1	[{"added": {}}]	22	1
2198	2026-04-09 11:35:19.567835-03	1232	1232 - (2026-04-09)-(Rip)-(Misto)-(15760)	1	[{"added": {}}]	22	1
2199	2026-04-09 11:37:26.466559-03	1232	1232 - (2026-04-09)-(Rip)-(Misto)-(440)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2200	2026-04-09 11:41:18.599463-03	1233	1233 - (2026-04-09)-(PA PME Gabinete do Comando Geral)-(Misto)-(15320)	1	[{"added": {}}]	22	1
2201	2026-04-09 11:54:51.750001-03	1233	1233 - (2026-04-09)-(PA PME Gabinete do Comando Geral)-(Misto)-(1960)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2202	2026-04-09 14:42:22.05277-03	1234	1234 - (2026-04-09)-(Vale - Mina de Carajás)-(Papel e Papelão)-(2240)	1	[{"added": {}}]	22	1
2203	2026-04-09 15:43:42.872305-03	1235	1235 - (2026-04-09)-(Canopus Veículos)-(Misto)-(240)	1	[{"added": {}}]	22	1
2204	2026-04-09 16:11:29.34559-03	1237	1237 - (2026-04-09)-(Vale - Mina de Carajás)-(Papel e Papelão)-(20470)	1	[{"added": {}}]	22	1
2205	2026-04-09 16:20:45.429905-03	1237	1237 - (2026-04-09)-(Vale - Mina de Carajás)-(Papel e Papelão)-(2860)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2206	2026-04-09 16:43:29.33352-03	69	Israel Miranda	1	[{"added": {}}]	20	1
2207	2026-04-09 16:43:46.951225-03	60	SVX5B88	1	[{"added": {}}]	26	1
2208	2026-04-09 16:45:30.818378-03	1238	1238 - (2026-04-09)-(Agropecuária Oliveira)-(None)-(45490)	1	[{"added": {}}]	22	1
2209	2026-04-09 16:46:16.532476-03	1238	1238 - (2026-04-09)-(Agropecuária Oliveira)-(None)-(45490)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
2210	2026-04-09 16:50:39.803056-03	1238	1238 - (2026-04-09)-(Agropecuária Oliveira)-(None)-(45490)	2	[]	22	1
2211	2026-04-09 17:04:08.688215-03	61	RSF0G28	1	[{"added": {}}]	26	1
2212	2026-04-09 17:04:31.524365-03	1239	1239 - (2026-04-09)-(Vale - Serra Leste)-(Plástico)-(1340)	1	[{"added": {}}]	22	1
2213	2026-04-09 18:07:51.515244-03	1238	1238 - (2026-04-09)-(Agropecuária Oliveira)-(None)-(28970)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2214	2026-04-10 08:11:10.049078-03	1213	1213 - (2026-04-06)-(Litucera)-(Misto)-(7520)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
2215	2026-04-10 08:39:55.297423-03	1149	1149 - (2026-03-24)-(VIX Ambiental)-(Misto de Perigosos)-(11890)	2	[{"changed": {"fields": ["Cliente", "Res\\u00edduo"]}}]	22	1
2216	2026-04-10 08:44:06.51612-03	1137	1137 - (2026-03-23)-(VIX Ambiental)-(Misto de Perigosos)-(11890)	2	[{"changed": {"fields": ["Motorista", "Placa", "Pb", "Tara"]}}]	22	1
2217	2026-04-10 08:44:17.260809-03	1137	1137 - (2026-03-23)-(VIX Ambiental)-(Misto de Perigosos)-(11890)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
2218	2026-04-10 08:44:28.536932-03	1137	1137 - (2026-03-24)-(VIX Ambiental)-(Misto de Perigosos)-(11890)	2	[{"changed": {"fields": ["Data"]}}]	22	1
2219	2026-04-10 08:45:10.355507-03	1149	1149 - (2026-03-24)-(VIX Ambiental)-(Misto de Perigosos)-(11890)	3		22	1
2220	2026-04-10 08:46:24.843036-03	1173	1173 - (2026-03-31)-(Litucera)-(Misto)-(14650)	2	[{"changed": {"fields": ["Placa"]}}]	22	1
2221	2026-04-10 08:47:59.456222-03	1213	1213 - (2026-04-06)-(Litucera)-(Misto)-(7520)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
2222	2026-04-10 08:51:01.088666-03	1213	1213 - (2026-04-06)-(Litucera)-(Misto)-(11710)	2	[{"changed": {"fields": ["Motorista", "Placa", "Pb", "Tara", "Adi\\u00e7\\u00e3o"]}}]	22	1
2223	2026-04-10 09:40:52.112732-03	1213	1213 - (2026-04-10)-(Litucera)-(Misto)-(11710)	2	[{"changed": {"fields": ["Data"]}}]	22	1
2224	2026-04-10 09:51:04.760785-03	1240	1240 - (2026-04-10)-(Sotreq - Parauapebas)-(Madeira)-(16720)	1	[{"added": {}}]	22	1
2225	2026-04-10 10:30:26.806972-03	1240	1240 - (2026-04-10)-(Sotreq - Parauapebas)-(Madeira)-(3030)	2	[{"changed": {"fields": ["Tara", "Os"]}}]	22	1
2226	2026-04-10 11:17:31.598932-03	1241	1241 - (2026-04-10)-(VIX Ambiental)-(Misto de Perigosos)-(13450)	1	[{"added": {}}]	22	1
2227	2026-04-10 14:55:40.191106-03	1242	1242 - (2026-04-10)-(Litucera)-(Misto)-(14090)	1	[{"added": {}}]	22	1
2228	2026-04-10 15:00:19.143993-03	1242	1242 - (2026-04-10)-(Litucera)-(Misto)-(14090)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
2229	2026-04-10 15:11:47.432865-03	1243	1243 - (2026-04-10)-(Litucera)-(Misto)-(6080)	1	[{"added": {}}]	22	1
2230	2026-04-10 15:11:58.632372-03	1243	1243 - (2026-04-10)-(Litucera)-(Misto)-(6080)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
2231	2026-04-10 18:03:58.293562-03	1244	1244 - (2026-04-10)-(Correias Mercúrio)-(Cavaco)-(25650)	1	[{"added": {}}]	22	1
2232	2026-04-13 08:51:39.430892-03	1245	1245 - (2026-04-13)-(Geominas)-(Misto)-(13030)	1	[{"added": {}}]	22	1
2233	2026-04-13 08:54:31.463127-03	1246	1246 - (2026-04-13)-(Tecnoloc)-(Misto de Perigosos)-(510)	1	[{"added": {}}]	22	1
2234	2026-04-13 09:06:18.962649-03	1245	1245 - (2026-04-13)-(Geominas)-(Misto)-(460)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2235	2026-04-13 09:30:24.824339-03	70	Ruan	1	[{"added": {}}]	20	1
2236	2026-04-13 09:30:57.962397-03	62	PSC8H77	1	[{"added": {}}]	26	1
2237	2026-04-13 09:31:18.449281-03	1247	1247 - (2026-04-11)-(IPC)-(Plástico)-(8340)	1	[{"added": {}}]	22	1
2238	2026-04-13 09:47:41.180066-03	1248	1248 - (2026-04-13)-(IPC)-(Plástico)-(None)	1	[{"added": {}}]	22	1
2239	2026-04-13 10:58:19.966125-03	1249	1249 - (2026-04-13)-(Civil Master)-(Misto)-(1500)	1	[{"added": {}}]	22	1
2240	2026-04-13 12:00:22.74589-03	1248	1248 - (2026-04-13)-(IPC)-(Plástico)-(10210)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2241	2026-04-13 14:15:45.818643-03	1250	1250 - (2026-04-13)-(Geosol)-(Misto de Perigosos)-(410)	1	[{"added": {}}]	22	1
2242	2026-04-13 14:19:08.704065-03	1251	1251 - (2026-04-13)-(Vale - Mina de Carajás)-(Plástico)-(3670)	1	[{"added": {}}]	22	1
2243	2026-04-13 14:30:57.089028-03	1252	1252 - (2026-04-13)-(IPC)-(Plástico)-(None)	1	[{"added": {}}]	22	1
2244	2026-04-13 15:13:51.984827-03	1252	1252 - (2026-04-13)-(IPC)-(Plástico)-(1920)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2245	2026-04-13 15:14:30.486418-03	1252	1252 - (2026-04-13)-(IPC)-(Plástico)-(1920)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
2246	2026-04-13 15:22:37.238809-03	1253	1253 - (2026-04-13)-(IPC)-(Plástico)-(1110)	1	[{"added": {}}]	22	1
2247	2026-04-13 15:28:21.243373-03	1254	1254 - (2026-04-13)-(IPC)-(Plástico)-(None)	1	[{"added": {}}]	22	1
2248	2026-04-13 15:32:12.247147-03	1254	1254 - (2026-04-13)-(IPC)-(Plástico)-(1360)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2249	2026-04-13 15:37:26.766733-03	1255	1255 - (2026-04-13)-(Condomínio Nova Vida)-(Misto)-(13360)	1	[{"added": {}}]	22	1
2250	2026-04-13 15:51:47.205692-03	1255	1255 - (2026-04-13)-(Condomínio Nova Vida)-(Misto)-(960)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2251	2026-04-13 15:59:52.983664-03	1256	1256 - (2026-04-13)-(IPC)-(Plástico)-(920)	1	[{"added": {}}]	22	1
2252	2026-04-13 16:10:38.406512-03	1257	1257 - (2026-04-13)-(IPC)-(Plástico)-(5110)	1	[{"added": {}}]	22	1
2253	2026-04-13 16:11:56.186882-03	1258	1258 - (2026-04-13)-(IPC)-(Plástico)-(None)	1	[{"added": {}}]	22	1
2254	2026-04-13 16:35:18.17462-03	1257	1257 - (2026-04-13)-(IPC)-(Plástico)-(220)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2255	2026-04-13 16:41:41.707183-03	1258	1258 - (2026-04-13)-(IPC)-(Plástico)-(None)	2	[{"changed": {"fields": ["Tara", "Adi\\u00e7\\u00e3o"]}}]	22	1
2256	2026-04-13 16:45:30.056317-03	1258	1258 - (2026-04-13)-(IPC)-(Plástico)-(2180)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2257	2026-04-13 17:08:09.829223-03	1259	1259 - (2026-04-13)-(Geosol)-(Misto de CSAO)-(7770)	1	[{"added": {}}]	22	1
2258	2026-04-13 17:11:14.325124-03	1260	1260 - (2026-04-13)-(FLSmidth)-(Papelão)-(210)	1	[{"added": {}}]	22	1
2259	2026-04-13 17:13:56.214032-03	1261	1261 - (2026-04-13)-(FLSmidth)-(Misto)-(13490)	1	[{"added": {}}]	22	1
2260	2026-04-13 17:31:43.549053-03	1261	1261 - (2026-04-13)-(FLSmidth)-(Misto)-(450)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2261	2026-04-13 17:35:40.756861-03	1259	1259 - (2026-04-13)-(Geosol)-(Misto de CSAO)-(2880)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2262	2026-04-14 08:26:53.280489-03	1262	1262 - (2026-04-13)-(FLSmidth)-(Madeira)-(490)	1	[{"added": {}}]	22	1
2263	2026-04-14 08:27:04.637107-03	1262	1262 - (2026-04-13)-(FLSmidth)-(Madeira)-(490)	2	[{"changed": {"fields": ["Os"]}}]	22	1
2264	2026-04-15 08:34:53.628256-03	1263	1263 - (2026-04-14)-(OZ - Antas Norte)-(Misto)-(14200)	1	[{"added": {}}]	22	1
2265	2026-04-15 08:38:07.641999-03	1264	1264 - (2026-04-15)-(Alterosa Pneus)-(Madeira)-(11670)	1	[{"added": {}}]	22	1
2266	2026-04-15 08:45:00.984295-03	1265	1265 - (2026-04-15)-(IPC)-(Plástico)-(None)	1	[{"added": {}}]	22	1
2267	2026-04-15 08:57:05.514254-03	1263	1263 - (2026-04-14)-(OZ - Antas Norte)-(Misto)-(1220)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2268	2026-04-15 09:40:48.448256-03	1266	1266 - (2026-04-15)-(Vale - Mina de Carajás)-(Plástico)-(16460)	1	[{"added": {}}]	22	1
2269	2026-04-15 09:45:53.808276-03	1266	1266 - (2026-04-15)-(Vale - Mina de Carajás)-(Plástico)-(2630)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2270	2026-04-15 10:56:51.227798-03	1267	1267 - (2026-04-15)-(Friboi Frigorifico JBS)-(Cavaco)-(27210)	1	[{"added": {}}]	22	1
2271	2026-04-15 11:37:17.67505-03	1265	1265 - (2026-04-15)-(IPC)-(Plástico)-(9730)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2272	2026-04-15 11:47:38.31401-03	1268	1268 - (2026-04-15)-(Plangecon)-(Misto de Perigosos)-(1050)	1	[{"added": {}}]	22	1
2273	2026-04-15 14:14:53.311739-03	1269	1269 - (2026-04-15)-(Alterosa Pneus)-(Madeira)-(11230)	1	[{"added": {}}]	22	1
2274	2026-04-15 16:02:33.063122-03	1270	1270 - (2026-04-15)-(Vale - Mina de Carajás)-(Plástico)-(21110)	1	[{"added": {}}]	22	1
2275	2026-04-16 08:11:59.390209-03	1270	1270 - (2026-04-15)-(Vale - Mina de Carajás)-(Plástico)-(21109)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2276	2026-04-16 08:12:07.291172-03	1270	1270 - (2026-04-15)-(Vale - Mina de Carajás)-(Plástico)-(1280)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2277	2026-04-16 08:16:54.165604-03	1272	1272 - (2026-04-15)-(Sotreq - Parauapebas)-(Madeira)-(0)	1	[{"added": {}}]	22	1
2278	2026-04-16 08:19:06.099967-03	1273	1273 - (2026-04-15)-(OZ - Pedra Branca)-(Sucata de Cobre)-(14870)	1	[{"added": {}}]	22	1
2279	2026-04-16 08:20:34.260941-03	1274	1274 - (2026-04-15)-(Geosol)-(Misto de CSAO)-(2390)	1	[{"added": {}}]	22	1
2280	2026-04-16 08:23:39.939438-03	1272	1272 - (2026-04-15)-(Sotreq - Parauapebas)-(Madeira)-(0)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2281	2026-04-16 08:26:05.219866-03	1272	1272 - (2026-04-15)-(Sotreq - Parauapebas)-(Madeira)-(2370)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2282	2026-04-16 09:24:28.081745-03	1273	1273 - (2026-04-15)-(OZ - Pedra Branca)-(Sucata de Cobre)-(1970)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2283	2026-04-16 09:24:47.410267-03	1273	1273 - (2026-04-15)-(OZ - Pedra Branca)-(Sucata de Cobre)-(1970)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
2284	2026-04-16 09:29:30.406872-03	71	Paulo	1	[{"added": {}}]	20	1
2285	2026-04-16 09:29:52.359426-03	63	JJD6G46	1	[{"added": {}}]	26	1
2286	2026-04-16 09:30:06.072406-03	1275	1275 - (2026-04-16)-(IPC)-(Papelão)-(None)	1	[{"added": {}}]	22	1
2287	2026-04-16 10:47:59.465498-03	1276	1276 - (2026-04-16)-(OZ - Pedra Branca)-(Misto de Perigosos)-(1010)	1	[{"added": {}}]	22	1
2288	2026-04-16 10:50:44.591218-03	1277	1277 - (2026-04-16)-(Geosol)-(Misto de CSAO)-(6800)	1	[{"added": {}}]	22	1
2289	2026-04-16 11:55:17.489867-03	1275	1275 - (2026-04-16)-(IPC)-(Papelão)-(22180)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2290	2026-04-16 12:01:23.317055-03	1277	1277 - (2026-04-16)-(Geosol)-(Misto de CSAO)-(1730)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2291	2026-04-16 14:30:27.96632-03	1278	1278 - (2026-04-16)-(Vale - Mina de Carajás)-(Papelão)-(3050)	1	[{"added": {}}]	22	1
2292	2026-04-16 15:20:16.112997-03	1279	1279 - (2026-04-16)-(Prefeitura de Parauapebas)-(Composto Orgânico)-(12230)	1	[{"added": {}}]	22	1
2293	2026-04-16 15:20:52.483658-03	1279	1279 - (2026-04-16)-(KGR - Base Matriz)-(Composto Orgânico)-(12230)	2	[{"changed": {"fields": ["Cliente"]}}]	22	1
2294	2026-04-16 15:22:36.924211-03	1279	1279 - (2026-04-16)-(KGR - Base Matriz)-(Composto Orgânico)-(11230)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2295	2026-04-16 17:39:55.794514-03	1280	1280 - (2026-04-16)-(Geosol)-(Misto de Perigosos)-(580)	1	[{"added": {}}]	22	1
2296	2026-04-16 17:40:58.647169-03	1281	1281 - (2026-04-16)-(Geosol)-(Misto)-(12830)	1	[{"added": {}}]	22	1
2297	2026-04-16 17:42:04.336054-03	1282	1282 - (2026-04-16)-(Ômega Service)-(Misto de Perigosos)-(1010)	1	[{"added": {}}]	22	1
2298	2026-04-17 09:12:30.282752-03	1280	1280 - (2026-04-16)-(Geosol)-(Misto)-(580)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
2299	2026-04-17 11:45:50.141724-03	1283	1283 - (2026-04-17)-(Aena)-(Misto)-(550)	1	[{"added": {}}]	22	1
2300	2026-04-17 11:47:58.834483-03	1284	1284 - (2026-04-17)-(PA PME Gabinete do Comando Geral)-(Misto)-(290)	1	[{"added": {}}]	22	1
2301	2026-04-17 11:51:28.141317-03	1285	1285 - (2026-04-17)-(Canopus Veículos)-(Misto)-(10380)	1	[{"added": {}}]	22	1
2302	2026-04-17 12:00:00.94404-03	1285	1285 - (2026-04-17)-(Canopus Veículos)-(Misto)-(460)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2303	2026-04-17 14:12:08.984031-03	1286	1286 - (2026-04-17)-(Geominas)-(Misto de Perigosos)-(7880)	1	[{"added": {}}]	22	1
2304	2026-04-17 14:15:41.79207-03	1287	1287 - (2026-04-17)-(Vale - Mina de Carajás)-(Plástico)-(21090)	1	[{"added": {}}]	22	1
2305	2026-04-17 14:17:59.30403-03	1286	1286 - (2026-04-17)-(Geominas)-(Misto de Perigosos)-(910)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2306	2026-04-17 14:34:55.148691-03	1287	1287 - (2026-04-17)-(Vale - Mina de Carajás)-(Plástico)-(1370)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2307	2026-04-17 15:26:17.799146-03	1288	1288 - (2026-04-17)-(Epiroc)-(Papelão)-(9700)	1	[{"added": {}}]	22	1
2308	2026-04-17 15:38:39.986941-03	1288	1288 - (2026-04-17)-(Epiroc)-(Papelão)-(160)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2426	2026-07-16 10:20:27.683412-03	19	Mateus da S. Araújo	2	[{"changed": {"fields": ["Abrevia\\u00e7\\u00e3o"]}}]	20	1
2309	2026-04-17 15:47:09.781329-03	1221	1221 - (2026-04-07)-(OZ - Antas Norte)-(Misto)-(13410)	2	[{"changed": {"fields": ["Placa"]}}]	22	1
2310	2026-04-17 15:49:38.906505-03	1289	1289 - (2026-04-17)-(Cerâmica Carajás)-(Cavaco)-(24580)	1	[{"added": {}}]	22	1
2311	2026-04-20 14:20:30.819074-03	72	Jone	1	[{"added": {}}]	20	1
2312	2026-04-20 14:21:10.303414-03	64	SFP8G55	1	[{"added": {}}]	26	1
2313	2026-04-20 14:22:32.08112-03	1290	1290 - (2026-04-20)-(Agropecuária Oliveira)-(None)-(45590)	1	[{"added": {}}]	22	1
2314	2026-04-20 14:22:55.235022-03	1290	1290 - (2026-04-20)-(Agropecuária Oliveira)-(None)-(45590)	2	[{"changed": {"fields": ["Entrada"]}}]	22	1
2315	2026-04-20 14:23:13.308306-03	1290	1290 - (2026-04-20)-(Agropecuária Oliveira)-(None)-(45590)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
2316	2026-04-20 14:23:28.013327-03	1290	1290 - (2026-04-20)-(Agropecuária Oliveira)-(None)-(45590)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
2317	2026-04-20 14:23:37.028281-03	1290	1290 - (2026-04-20)-(Agropecuária Oliveira)-(None)-(45590)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
2318	2026-04-20 14:24:00.058023-03	1290	1290 - (2026-04-20)-(Agropecuária Oliveira)-(None)-(45590)	2	[]	22	1
2319	2026-04-20 16:00:25.271595-03	1290	1290 - (2026-04-20)-(Agropecuária Oliveira)-(None)-(29310)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2320	2026-04-20 16:12:48.476796-03	73	Erilson A. Lima	1	[{"added": {}}]	20	1
2321	2026-04-20 16:12:53.732974-03	73	Erilson A. Lima	2	[{"changed": {"fields": ["Empresa"]}}]	20	1
2322	2026-04-20 16:13:18.720385-03	65	OTV3J14	1	[{"added": {}}]	26	1
2323	2026-04-20 16:13:46.88932-03	1291	1291 - (2026-04-20)-(Cerâmica Carajás)-(Cavaco)-(29870)	1	[{"added": {}}]	22	1
2324	2026-04-20 16:36:28.334102-03	77	Reci Borrachas	1	[{"added": {}}]	19	1
2325	2026-04-20 16:39:52.29041-03	1292	1292 - (2026-04-20)-(Reci Borrachas)-(Pneu)-(6290)	1	[{"added": {}}]	22	1
2326	2026-04-20 16:43:02.211832-03	1293	1293 - (2026-04-20)-(Plangecon)-(Misto)-(50)	1	[{"added": {}}]	22	1
2327	2026-04-20 16:43:21.722263-03	1294	1294 - (2026-04-20)-(Plangecon)-(Papelão)-(160)	1	[{"added": {}}]	22	1
2328	2026-04-20 16:43:28.854712-03	1293	1293 - (2026-04-20)-(Plangecon)-(Plástico)-(50)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
2329	2026-04-20 16:49:39.26197-03	1295	1295 - (2026-04-20)-(Reci Borrachas)-(Pneu)-(3450)	1	[{"added": {}}]	22	1
2330	2026-04-20 17:00:01.597513-03	1296	1296 - (2026-04-20)-(Rip)-(Misto)-(13190)	1	[{"added": {}}]	22	1
2331	2026-04-20 17:00:08.211748-03	1296	1296 - (2026-04-20)-(Rip)-(Misto)-(13190)	2	[{"changed": {"fields": ["Entrada"]}}]	22	1
2332	2026-04-20 17:19:00.689668-03	1296	1296 - (2026-04-20)-(Rip)-(Misto)-(570)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2333	2026-04-20 18:14:07.176951-03	1297	1297 - (2026-04-20)-(OZ - Pedra Branca)-(Misto)-(520)	1	[{"added": {}}]	22	1
2334	2026-04-20 18:14:17.075214-03	1298	1298 - (2026-04-20)-(OZ - Pedra Branca)-(Misto)-(620)	1	[{"added": {}}]	22	1
2335	2026-04-20 18:15:44.966463-03	1298	1298 - (2026-04-20)-(OZ - Pedra Branca)-(Sucata de Cobre)-(620)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
2336	2026-04-22 08:45:16.647156-03	1299	1299 - (2026-04-22)-(VIX Ambiental)-(Misto de Perigosos)-(12380)	1	[{"added": {}}]	22	1
2337	2026-04-22 08:57:46.563332-03	1300	1300 - (2026-04-22)-(Litucera)-(Misto)-(12110)	1	[{"added": {}}]	22	1
2338	2026-04-22 09:02:16.991591-03	1301	1301 - (2026-04-22)-(Cerâmica Carajás)-(Cavaco)-(None)	1	[{"added": {}}]	22	1
2339	2026-04-22 10:01:07.2161-03	1302	1302 - (2026-04-22)-(Friboi Frigorifico JBS)-(Cavaco)-(28480)	1	[{"added": {}}]	22	1
2340	2026-04-22 10:33:21.975707-03	1303	1303 - (2026-04-22)-(Intertek)-(Misto)-(0)	1	[{"added": {}}]	22	1
2341	2026-04-22 10:35:21.797047-03	1304	1304 - (2026-04-22)-(Condomínio Nova Vida)-(Misto)-(13780)	1	[{"added": {}}]	22	1
2342	2026-04-22 10:45:41.090789-03	1304	1304 - (2026-04-22)-(Condomínio Nova Vida)-(Misto)-(1390)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2343	2026-04-22 14:08:03.179707-03	1301	1301 - (2026-04-22)-(Cerâmica Carajás)-(Cavaco)-(30080)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2344	2026-04-22 14:57:20.094192-03	1305	1305 - (2026-04-22)-(Esco)-(Madeira)-(870)	1	[{"added": {}}]	22	1
2345	2026-04-22 15:00:31.990332-03	37	Sucata de Aluminio	1	[{"added": {}}]	23	1
2346	2026-04-22 15:03:37.767107-03	1306	1306 - (2026-04-22)-(Plangecon)-(Sucata de Aluminio)-(190)	1	[{"added": {}}]	22	1
2347	2026-04-22 15:05:17.278228-03	1306	1306 - (2026-04-22)-(Plangecon)-(Misto de Perigosos)-(190)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
2348	2026-04-22 15:06:24.571079-03	1306	1306 - (2026-04-22)-(Plangecon)-(Misto de Perigosos)-(190)	2	[{"changed": {"fields": ["Entrada"]}}]	22	1
2349	2026-04-22 15:07:57.590455-03	1306	1306 - (2026-04-22)-(Plangecon)-(Sucata de Aluminio)-(9610)	2	[{"changed": {"fields": ["Res\\u00edduo", "Pb", "Tara"]}}]	22	1
2350	2026-04-22 15:10:00.039864-03	1306	1306 - (2026-04-22)-(Plangecon)-(Misto de Perigosos)-(190)	2	[{"changed": {"fields": ["Res\\u00edduo", "Pb", "Tara"]}}]	22	1
2351	2026-04-22 15:11:00.953486-03	1307	1307 - (2026-04-22)-(Plangecon)-(Sucata de Aluminio)-(9610)	1	[{"added": {}}]	22	1
2352	2026-04-22 15:14:21.171184-03	1308	1308 - (2026-04-22)-(OZ - Pedra Branca)-(Sucata de Cobre)-(10720)	1	[{"added": {}}]	22	1
2353	2026-04-22 15:16:17.382617-03	1308	1308 - (2026-04-22)-(OZ - Pedra Branca)-(Sucata de Cobre)-(10720)	2	[]	22	1
2354	2026-04-22 15:19:46.433659-03	1309	1309 - (2026-04-22)-(IPC)-(Plástico)-(-1030)	1	[{"added": {}}]	22	1
2355	2026-04-22 15:20:05.277906-03	1309	1309 - (2026-04-22)-(IPC)-(Plástico)-(1030)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
2356	2026-04-22 15:21:30.20769-03	1310	1310 - (2026-04-22)-(IPC)-(Plástico)-(1200)	1	[{"added": {}}]	22	1
2357	2026-04-22 15:21:52.0972-03	1310	1310 - (2026-04-22)-(IPC)-(Plástico)-(1200)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
2358	2026-04-22 15:23:49.394731-03	1311	1311 - (2026-04-22)-(IPC)-(Plástico)-(720)	1	[{"added": {}}]	22	1
2359	2026-04-22 15:25:23.884449-03	1312	1312 - (2026-04-22)-(IPC)-(Plástico)-(240)	1	[{"added": {}}]	22	1
2360	2026-04-22 16:06:41.160365-03	1307	1307 - (2026-04-22)-(Plangecon)-(Sucata de Aluminio)-(180)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2361	2026-04-22 16:11:09.194957-03	1308	1308 - (2026-04-22)-(OZ - Pedra Branca)-(Sucata de Cobre)-(670)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2362	2026-04-22 16:50:06.754161-03	1313	1313 - (2026-04-22)-(IPC)-(Plástico)-(2430)	1	[{"added": {}}]	22	1
2363	2026-04-22 16:58:11.436638-03	1314	1314 - (2026-04-22)-(Geosol)-(Misto)-(15140)	1	[{"added": {}}]	22	1
2364	2026-04-22 17:05:26.850144-03	1310	1310 - (2026-04-22)-(IPC)-(Plástico)-(1200)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
2365	2026-04-22 17:40:35.763535-03	1314	1314 - (2026-04-22)-(Geosol)-(Misto)-(2100)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2366	2026-04-23 10:46:17.624434-03	1315	1315 - (2026-04-23)-(Plangecon)-(Madeira)-(370)	1	[{"added": {}}]	22	1
2367	2026-04-23 10:52:47.782601-03	1316	1316 - (2026-04-23)-(Plangecon)-(Misto)-(1890)	1	[{"added": {}}]	22	1
2368	2026-04-23 10:55:12.811492-03	1316	1316 - (2026-04-23)-(Intertek)-(Misto)-(1890)	2	[{"changed": {"fields": ["Cliente"]}}]	22	1
2369	2026-04-23 11:09:57.8325-03	1317	1317 - (2026-04-23)-(Plangecon)-(Madeira)-(9980)	1	[{"added": {}}]	22	1
2370	2026-04-23 11:15:36.987972-03	1300	1300 - (2026-04-22)-(Litucera)-(Misto)-(13050)	2	[{"changed": {"fields": ["Motorista", "Placa", "Pb", "Tara"]}}]	22	1
2371	2026-04-23 11:15:42.289139-03	1300	1300 - (2026-04-23)-(Litucera)-(Misto)-(13050)	2	[{"changed": {"fields": ["Data"]}}]	22	1
2372	2026-04-23 11:17:40.794105-03	1317	1317 - (2026-04-23)-(Plangecon)-(Madeira)-(480)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2373	2026-04-23 11:19:49.112691-03	1318	1318 - (2026-04-23)-(Cerâmica Carajás)-(Cavaco)-(28820)	1	[{"added": {}}]	22	1
2374	2026-04-23 14:28:43.657123-03	1319	1319 - (2026-04-23)-(Vale - Mina de Carajás)-(Papelão)-(24030)	1	[{"added": {}}]	22	1
2375	2026-04-23 14:29:28.089064-03	1320	1320 - (2026-04-23)-(Vale - Mina de Carajás)-(Plástico Maleável)-(21480)	1	[{"added": {}}]	22	1
2376	2026-04-23 14:29:32.512406-03	1319	1319 - (2026-04-23)-(Vale - Mina de Carajás)-(Papelão)-(24030)	2	[{"changed": {"fields": ["Entrada"]}}]	22	1
2377	2026-04-23 14:31:26.064185-03	1299	1299 - (2026-04-22)-(VIX Ambiental)-(Misto de Perigosos)-(13750)	2	[{"changed": {"fields": ["Motorista", "Placa", "Pb", "Tara"]}}]	22	1
2378	2026-04-23 14:31:41.634446-03	1299	1299 - (2026-04-23)-(VIX Ambiental)-(Misto de Perigosos)-(13750)	2	[{"changed": {"fields": ["Data"]}}]	22	1
2379	2026-04-23 14:36:12.740697-03	1319	1319 - (2026-04-23)-(Vale - Mina de Carajás)-(Papelão)-(2880)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2380	2026-04-23 14:44:05.459901-03	1320	1320 - (2026-04-23)-(Vale - Mina de Carajás)-(Plástico Maleável)-(1840)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2381	2026-04-23 15:45:38.38459-03	1321	1321 - (2026-04-23)-(Armac)-(Misto de Perigosos)-(0)	1	[{"added": {}}]	22	1
2382	2026-04-23 15:45:50.766461-03	1322	1322 - (2026-04-23)-(Armac)-(Plástico)-(0)	1	[{"added": {}}]	22	1
2383	2026-04-23 15:53:20.767552-03	1321	1321 - (2026-04-23)-(Armac)-(Misto de Perigosos)-(740)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
2384	2026-04-23 15:54:37.078003-03	1323	1323 - (2026-04-23)-(Sotreq - Canaã)-(Plástico)-(8280)	1	[{"added": {}}]	22	1
2385	2026-04-23 15:55:18.490502-03	1322	1322 - (2026-04-23)-(Armac)-(Plástico)-(10890)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2386	2026-04-23 16:02:49.800912-03	1323	1323 - (2026-04-23)-(Sotreq - Canaã)-(Plástico)-(110)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2387	2026-04-23 16:04:41.747311-03	1324	1324 - (2026-04-23)-(Sotreq - Canaã)-(Misto)-(8170)	1	[{"added": {}}]	22	1
2388	2026-04-23 16:14:43.739783-03	1325	1325 - (2026-04-23)-(Sotreq - Canaã)-(Papelão)-(7860)	1	[{"added": {}}]	22	1
2389	2026-04-23 16:20:21.315982-03	1322	1322 - (2026-04-23)-(Armac)-(Plástico)-(980)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2390	2026-04-23 16:24:50.959363-03	1324	1324 - (2026-04-23)-(Sotreq - Canaã)-(Misto)-(310)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2391	2026-04-23 16:27:18.607341-03	1326	1326 - (2026-04-23)-(OZ - Antas Norte)-(Sucata Eletrônica)-(13960)	1	[{"added": {}}]	22	1
2392	2026-04-23 16:27:45.410244-03	1327	1327 - (2026-04-23)-(OZ - Antas Norte)-(Misto)-(0)	1	[{"added": {}}]	22	1
2393	2026-04-23 17:01:01.458255-03	1325	1325 - (2026-04-23)-(Sotreq - Canaã)-(Papelão)-(540)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2394	2026-04-23 17:05:59.486609-03	1328	1328 - (2026-04-23)-(Sotreq - Canaã)-(Madeira)-(7320)	1	[{"added": {}}]	22	1
2395	2026-04-23 17:35:47.090542-03	1328	1328 - (2026-04-23)-(Sotreq - Canaã)-(Madeira)-(720)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2396	2026-04-23 17:47:36.783282-03	1329	1329 - (2026-04-23)-(Vale - Serra Leste)-(Papelão)-(3060)	1	[{"added": {}}]	22	1
2397	2026-04-23 17:51:47.293138-03	1330	1330 - (2026-04-23)-(Partage Shopping)-(Papelão)-(13940)	1	[{"added": {}}]	22	1
2398	2026-04-23 17:58:27.319044-03	1330	1330 - (2026-04-23)-(Partage Shopping)-(Papelão)-(2660)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2399	2026-04-24 09:44:09.556432-03	1326	1326 - (2026-04-23)-(OZ - Antas Norte)-(Sucata Eletrônica)-(620)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
2400	2026-04-24 09:44:42.873793-03	1327	1327 - (2026-04-23)-(OZ - Antas Norte)-(Misto)-(330)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
2401	2026-04-24 09:48:48.10864-03	1316	1316 - (2026-04-23)-(Plangecon)-(Misto)-(1890)	2	[{"changed": {"fields": ["Cliente"]}}]	22	1
2402	2026-04-24 09:49:32.13195-03	1316	1316 - (2026-04-23)-(Plangecon)-(Misto)-(1890)	2	[{"changed": {"fields": ["Os"]}}]	22	1
2403	2026-04-24 09:49:45.626047-03	1316	1316 - (2026-04-23)-(Plangecon)-(RCC)-(1890)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
2404	2026-04-24 09:52:31.192542-03	1331	1331 - (2026-04-24)-(Armac)-(Madeira)-(1160)	1	[{"added": {}}]	22	1
2405	2026-04-24 09:54:25.606217-03	1303	1303 - (2026-04-22)-(Intertek)-(Misto)-(0)	3		22	1
2406	2026-04-24 09:56:09.284961-03	1332	1332 - (2026-04-24)-(Intertek)-(Misto)-(4770)	1	[{"added": {}}]	22	1
2407	2026-04-24 11:49:32.683631-03	74	Edcarlos P. Macedo	1	[{"added": {}}]	20	1
2408	2026-04-24 11:49:59.468597-03	1333	1333 - (2026-04-24)-(Geosol)-(Misto de CSAO)-(3630)	1	[{"added": {}}]	22	1
2409	2026-04-24 11:52:39.217529-03	1334	1334 - (2026-04-24)-(Canopus Veículos)-(Misto)-(190)	1	[{"added": {}}]	22	1
2410	2026-04-24 15:56:55.548557-03	1335	1335 - (2026-04-24)-(Vale - Mina de Carajás)-(Plástico Rígido)-(21790)	1	[{"added": {}}]	22	1
2411	2026-07-16 09:48:36.193591-03	75	Valdieni	1	[{"added": {}}]	20	1
2412	2026-07-16 09:49:36.621447-03	66	PRH5F99	1	[{"added": {}}]	26	1
2413	2026-07-16 09:50:00.234452-03	1336	1336 - (2026-07-16)-(Leopel)-(Papelão)-(None)	1	[{"added": {}}]	22	1
2414	2026-07-16 10:11:04.48196-03	76	Eduardo dos S. Campos	1	[{"added": {}}]	20	1
2415	2026-07-16 10:13:32.470931-03	1337	1337 - (2026-07-16)-(Plangecon)-(Misto de Perigosos)-(1040)	1	[{"added": {}}]	22	1
2416	2026-07-16 10:14:08.465443-03	1337	1337 - (2026-07-16)-(Plangecon)-(Misto de Perigosos)-(1040)	2	[{"changed": {"fields": ["Os"]}}]	22	1
2417	2026-07-16 10:17:07.708745-03	68	Andnilson da S. Sarafim	2	[{"changed": {"fields": ["Abrevia\\u00e7\\u00e3o"]}}]	20	1
2418	2026-07-16 10:17:23.350974-03	54	Antonio W da. Conceição	2	[{"changed": {"fields": ["Abrevia\\u00e7\\u00e3o"]}}]	20	1
2419	2026-07-16 10:17:40.993009-03	31	Cristiano dos R. Silva	2	[{"changed": {"fields": ["Abrevia\\u00e7\\u00e3o"]}}]	20	1
2420	2026-07-16 10:18:15.638204-03	52	Elissando C de. Sales	2	[{"changed": {"fields": ["Abrevia\\u00e7\\u00e3o", "Ativo"]}}]	20	1
2421	2026-07-16 10:18:39.805917-03	6	Evandro J. de Oliveira	2	[{"changed": {"fields": ["Abrevia\\u00e7\\u00e3o"]}}]	20	1
2422	2026-07-16 10:18:59.013687-03	32	Francinaldo L. da Silva	2	[{"changed": {"fields": ["Abrevia\\u00e7\\u00e3o"]}}]	20	1
2423	2026-07-16 10:19:19.888907-03	50	Gilson R. dos Santos	2	[{"changed": {"fields": ["Abrevia\\u00e7\\u00e3o"]}}]	20	1
2424	2026-07-16 10:19:48.573395-03	49	Jose A. G. da Silva	2	[{"changed": {"fields": ["Abrevia\\u00e7\\u00e3o"]}}]	20	1
2425	2026-07-16 10:20:14.09757-03	25	Luciano da S. Menedes	2	[{"changed": {"fields": ["Abrevia\\u00e7\\u00e3o"]}}]	20	1
2427	2026-07-16 10:21:25.486349-03	37	Olimpio F. de Oliveira	2	[{"changed": {"fields": ["Abrevia\\u00e7\\u00e3o"]}}]	20	1
2428	2026-07-16 10:21:40.592456-03	7	Rafael da S. Bezerra	2	[{"changed": {"fields": ["Abrevia\\u00e7\\u00e3o"]}}]	20	1
2429	2026-07-16 10:21:56.661075-03	28	Rivaldo A. de Sousa	2	[{"changed": {"fields": ["Abrevia\\u00e7\\u00e3o"]}}]	20	1
2430	2026-07-16 10:22:12.313188-03	38	Thiago N. de Araujo	2	[{"changed": {"fields": ["Abrevia\\u00e7\\u00e3o"]}}]	20	1
2431	2026-07-16 10:23:30.054191-03	23	Wanderson G. M. de Souza	2	[{"changed": {"fields": ["Abrevia\\u00e7\\u00e3o", "Ativo"]}}]	20	1
2432	2026-07-16 11:43:39.919797-03	1336	1336 - (2026-07-16)-(Leopel)-(Papelão)-(18160)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2433	2026-07-16 11:46:08.905365-03	1338	1338 - (2026-07-16)-(Armac)-(Misto de Perigosos)-(380)	1	[{"added": {}}]	22	1
2434	2026-07-16 11:46:28.163586-03	1339	1339 - (2026-07-16)-(Armac)-(Misto)-(7010)	1	[{"added": {}}]	22	1
2435	2026-07-16 11:48:44.14186-03	1339	1339 - (2026-07-16)-(Armac)-(Misto)-(280)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2436	2026-07-16 15:05:33.706663-03	1340	1340 - (2026-07-16)-(Esco)-(Madeira)-(360)	1	[{"added": {}}]	22	1
2437	2026-07-16 15:07:24.286493-03	1340	1340 - (2026-07-16)-(Esco)-(Madeira)-(360)	2	[{"changed": {"fields": ["Os"]}}]	22	1
2438	2026-07-16 15:16:16.085683-03	1341	1341 - (2026-07-16)-(Epiroc)-(Papelão)-(100)	1	[{"added": {}}]	22	1
2439	2026-07-16 16:51:55.260431-03	1342	1342 - (2026-07-16)-(FLSmidth)-(Papelão)-(12950)	1	[{"added": {}}]	22	1
2440	2026-07-16 16:52:10.059516-03	1343	1343 - (2026-07-16)-(FLSmidth)-(Plástico)-(12950)	1	[{"added": {}}]	22	1
2441	2026-07-16 16:57:54.006171-03	1342	1342 - (2026-07-16)-(FLSmidth)-(Papelão)-(80)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2442	2026-07-16 16:58:02.460679-03	1343	1343 - (2026-07-16)-(FLSmidth)-(Plástico)-(12870)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2443	2026-07-16 17:09:47.164112-03	1343	1343 - (2026-07-16)-(FLSmidth)-(Plástico)-(450)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2444	2026-07-16 17:14:11.243356-03	1343	1343 - (2026-07-16)-(FLSmidth)-(Plástico)-(140)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2445	2026-07-16 17:15:02.943782-03	1343	1343 - (2026-07-16)-(FLSmidth)-(Plástico)-(90)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2446	2026-07-16 17:17:31.801551-03	1343	1343 - (2026-07-16)-(FLSmidth)-(Plástico)-(130)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
2447	2026-07-17 08:31:51.868437-03	1344	1344 - (2026-07-16)-(FLSmidth)-(Misto)-(140)	1	[{"added": {}}]	22	1
2448	2026-07-17 09:03:44.538743-03	1345	1345 - (2026-07-17)-(Vale - Mina de Carajás)-(Plástico Rígido)-(5630)	1	[{"added": {}}]	22	1
2449	2026-07-17 09:48:58.834768-03	1346	1346 - (2026-07-17)-(Rip)-(Misto)-(13750)	1	[{"added": {}}]	22	1
2450	2026-07-17 10:21:20.637948-03	1346	1346 - (2026-07-17)-(Rip)-(Misto)-(490)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2451	2026-07-17 16:22:04.727702-03	1347	1347 - (2026-07-17)-(Geominas)-(Misto)-(220)	1	[{"added": {}}]	22	1
2452	2026-07-17 16:25:01.868873-03	1348	1348 - (2026-07-17)-(Vale - S11D)-(Plástico)-(24410)	1	[{"added": {}}]	22	1
2453	2026-07-17 16:26:30.759805-03	1349	1349 - (2026-07-17)-(Sotreq - Parauapebas)-(Madeira)-(15510)	1	[{"added": {}}]	22	1
2454	2026-07-17 16:31:59.609471-03	1349	1349 - (2026-07-17)-(Sotreq - Parauapebas)-(Madeira)-(1910)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2455	2026-07-17 16:37:52.767077-03	1348	1348 - (2026-07-17)-(Vale - S11D)-(Plástico)-(2900)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2456	2026-07-17 16:39:33.998911-03	1350	1350 - (2026-07-17)-(FLSmidth)-(Madeira)-(50)	1	[{"added": {}}]	22	1
2457	2026-07-17 16:53:36.295046-03	1351	1351 - (2026-07-17)-(Canopus Veículos)-(Misto)-(12550)	1	[{"added": {}}]	22	1
2458	2026-07-17 16:56:42.445544-03	1352	1352 - (2026-07-17)-(OZ - Pedra Branca)-(Misto de CSAO)-(2210)	1	[{"added": {}}]	22	1
2459	2026-07-17 16:58:35.466134-03	1353	1353 - (2026-07-17)-(Armac)-(Misto de Perigosos)-(5920)	1	[{"added": {}}]	22	1
2460	2026-07-17 17:09:02.210615-03	1351	1351 - (2026-07-17)-(Canopus Veículos)-(Misto)-(300)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2461	2026-07-17 17:12:28.368984-03	1353	1353 - (2026-07-17)-(Armac)-(Misto de Perigosos)-(680)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2462	2026-07-17 18:13:35.809255-03	67	RRQ8D06	1	[{"added": {}}]	26	1
2463	2026-07-17 18:21:32.120954-03	77	Wesley	1	[{"added": {}}]	20	1
2464	2026-07-17 18:23:04.92117-03	1354	1354 - (2026-07-17)-(Votorantim)-(Cavaco)-(48470)	1	[{"added": {}}]	22	1
2465	2026-07-17 18:23:09.023631-03	1354	1354 - (2026-07-17)-(Votorantim)-(Cavaco)-(28470)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2466	2026-07-20 11:20:10.493518-03	1355	1355 - (2026-07-20)-(Rip)-(Misto)-(10030)	1	[{"added": {}}]	22	1
2467	2026-07-20 11:23:41.523898-03	1355	1355 - (2026-07-20)-(Rip)-(Misto)-(320)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2468	2026-07-20 15:49:13.965489-03	1356	1356 - (2026-07-20)-(Reuse)-(Sucata Metálica Ferrosa)-(9720)	1	[{"added": {}}]	22	1
2469	2026-07-20 17:31:11.606731-03	1356	1356 - (2026-07-20)-(Reuse)-(Sucata Metálica Ferrosa)-(4680)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2470	2026-07-21 08:26:38.850827-03	1357	1357 - (2026-07-21)-(Votorantim)-(Cavaco)-(32630)	1	[{"added": {}}]	22	1
2471	2026-07-21 08:40:44.268274-03	1358	1358 - (2026-07-21)-(Vale - Mina de Carajás)-(Plástico)-(1)	1	[{"added": {}}]	22	1
2472	2026-07-21 09:14:36.845936-03	1358	1358 - (2026-07-21)-(Vale - Mina de Carajás)-(Plástico)-(1400)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
2473	2026-07-21 10:41:52.058244-03	1359	1359 - (2026-07-21)-(Intertek)-(Misto)-(15520)	1	[{"added": {}}]	22	1
2474	2026-07-21 10:47:34.224396-03	1360	1360 - (2026-07-21)-(Aena)-(Misto)-(5380)	1	[{"added": {}}]	22	1
2475	2026-07-21 14:27:36.799716-03	1359	1359 - (2026-07-21)-(Intertek)-(Misto)-(3280)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2476	2026-07-21 14:28:04.845823-03	1360	1360 - (2026-07-21)-(Aena)-(Misto)-(370)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2477	2026-07-21 14:49:14.591801-03	1361	1361 - (2026-07-21)-(PA PME Gabinete do Comando Geral)-(Misto)-(260)	1	[{"added": {}}]	22	1
2478	2026-07-21 14:50:26.581169-03	1362	1362 - (2026-07-21)-(Condomínio Nova Vida)-(Misto)-(670)	1	[{"added": {}}]	22	1
2479	2026-07-21 15:26:20.02194-03	1363	1363 - (2026-07-21)-(OZ - Antas Norte)-(Misto de Perigosos)-(8050)	1	[{"added": {}}]	22	1
2480	2026-07-21 15:41:49.767453-03	1363	1363 - (2026-07-21)-(OZ - Antas Norte)-(Misto de Perigosos)-(1250)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2481	2026-07-21 16:48:33.098245-03	1364	1364 - (2026-07-21)-(Hidral Press)-(Misto de Perigosos)-(None)	1	[{"added": {}}]	22	1
2482	2026-07-21 18:07:07.719452-03	1364	1364 - (2026-07-21)-(Hidral Press)-(Misto de Perigosos)-(310)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
2483	2026-07-22 08:55:37.106481-03	1365	1365 - (2026-07-22)-(Vale - Mina de Carajás)-(Plástico)-(18730)	1	[{"added": {}}]	22	1
2484	2026-07-22 09:28:50.066483-03	1365	1365 - (2026-07-22)-(Vale - Mina de Carajás)-(Plástico)-(1400)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2485	2026-07-22 09:29:41.274001-03	1366	1366 - (2026-07-22)-(Votorantim)-(Cavaco)-(28610)	1	[{"added": {}}]	22	1
2486	2026-07-22 09:30:08.805945-03	1366	1366 - (2026-07-22)-(Votorantim)-(Cavaco)-(28600)	2	[{"changed": {"fields": ["Tara", "Respons\\u00e1vel"]}}]	22	1
2487	2026-07-22 09:35:47.116655-03	1365	1365 - (2026-07-22)-(Vale - S11D)-(Plástico)-(1400)	2	[{"changed": {"fields": ["Cliente"]}}]	22	1
2488	2026-07-22 09:37:19.754305-03	1358	1358 - (2026-07-21)-(Vale - S11D)-(Plástico)-(1400)	2	[{"changed": {"fields": ["Cliente"]}}]	22	1
2489	2026-07-22 10:08:33.2791-03	1367	1367 - (2026-07-22)-(Sandvik)-(Papelão)-(13680)	1	[{"added": {}}]	22	1
2490	2026-07-22 10:09:35.240216-03	1368	1368 - (2026-07-22)-(Sandvik)-(Madeira)-(1)	1	[{"added": {}}]	22	1
2491	2026-07-22 10:15:13.299352-03	1367	1367 - (2026-07-22)-(Sandvik)-(Papelão)-(160)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2492	2026-07-22 10:18:00.117745-03	1368	1368 - (2026-07-22)-(Sandvik)-(Madeira)-(13520)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2493	2026-07-22 14:12:13.339129-03	1368	1368 - (2026-07-22)-(Sandvik)-(Madeira)-(570)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2494	2026-07-22 15:47:35.011134-03	1369	1369 - (2026-07-22)-(Vale - Mina de Carajás)-(Plástico)-(28740)	1	[{"added": {}}]	22	1
2495	2026-07-22 15:49:05.004713-03	1370	1370 - (2026-07-22)-(Cerâmica Carajás)-(Cavaco)-(19730)	1	[{"added": {}}]	22	1
2496	2026-07-22 16:04:50.076225-03	1371	1371 - (2026-07-22)-(Vale - Mina de Carajás)-(Plástico)-(1)	1	[{"added": {}}]	22	1
2497	2026-07-22 16:17:11.822371-03	1372	1372 - (2026-07-22)-(Epiroc)-(Papelão)-(12210)	1	[{"added": {}}]	22	1
2498	2026-07-22 16:27:19.307168-03	1372	1372 - (2026-07-22)-(Epiroc)-(Papelão)-(70)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2499	2026-07-22 16:34:49.426248-03	1373	1373 - (2026-07-22)-(OZ - Pedra Branca)-(Misto de Perigosos)-(1690)	1	[{"added": {}}]	22	1
2500	2026-07-22 16:41:00.138581-03	1369	1369 - (2026-07-22)-(Vale - Mina de Carajás)-(Plástico)-(5120)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2501	2026-07-22 16:44:56.879918-03	1371	1371 - (2026-07-22)-(Vale - Mina de Carajás)-(Plástico)-(21740)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2502	2026-07-22 16:47:43.283859-03	1372	1372 - (2026-07-22)-(Epiroc)-(Papelão)-(70)	2	[{"changed": {"fields": ["Os"]}}]	22	1
2503	2026-07-22 17:17:12.771168-03	1371	1371 - (2026-07-22)-(Vale - Mina de Carajás)-(Plástico)-(4470)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2504	2026-07-22 17:59:35.54898-03	1374	1374 - (2026-07-22)-(Sandvik)-(Misto de Perigosos)-(5900)	1	[{"added": {}}]	22	1
2505	2026-07-22 18:02:27.652373-03	1374	1374 - (2026-07-22)-(Sandvik)-(Misto de Perigosos)-(1020)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2506	2026-07-23 08:46:57.763396-03	78	Sucatem	1	[{"added": {}}]	19	1
2507	2026-07-23 08:48:58.451522-03	78	Cassiano	1	[{"added": {}}]	20	1
2508	2026-07-23 08:49:28.057692-03	68	MRH8B52	1	[{"added": {}}]	26	1
2509	2026-07-23 08:50:46.875406-03	1375	1375 - (2026-07-23)-(Sucatem)-(Madeira)-(4910)	1	[{"added": {}}]	22	1
2510	2026-07-23 09:16:25.551325-03	1376	1376 - (2026-07-23)-(Cerâmica Carajás)-(Cavaco)-(49080)	1	[{"added": {}}]	22	1
2511	2026-07-23 09:16:44.279054-03	1376	1376 - (2026-07-23)-(Cerâmica Carajás)-(Cavaco)-(26600)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2512	2026-07-23 09:47:47.112403-03	1375	1375 - (2026-07-23)-(Sucatem)-(Madeira)-(1550)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2513	2026-07-23 14:53:17.001914-03	1377	1377 - (2026-07-23)-(KGR - Pátio 2)-(Misto)-(1650)	1	[{"added": {}}]	22	1
2514	2026-07-23 14:58:26.396664-03	1378	1378 - (2026-07-23)-(Sotreq - Canaã)-(Papelão)-(260)	1	[{"added": {}}]	22	1
2515	2026-07-23 14:59:55.018659-03	1379	1379 - (2026-07-23)-(Sotreq - Canaã)-(Madeira)-(590)	1	[{"added": {}}]	22	1
2516	2026-07-23 15:02:10.372286-03	79	Eduardo	1	[{"added": {}}]	20	1
2517	2026-07-23 15:02:35.019233-03	69	KHD5870	1	[{"added": {}}]	26	1
2518	2026-07-23 15:03:18.746008-03	1380	1380 - (2026-07-23)-(IPC)-(Big Bag)-(8260)	1	[{"added": {}}]	22	1
2519	2026-07-23 15:53:46.502466-03	1381	1381 - (2026-07-23)-(Sotreq - Parauapebas)-(Madeira)-(15160)	1	[{"added": {}}]	22	1
2520	2026-07-23 16:13:32.674559-03	1381	1381 - (2026-07-23)-(Sotreq - Parauapebas)-(Madeira)-(1780)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2521	2026-07-23 16:18:55.598109-03	1382	1382 - (2026-07-23)-(FLSmidth)-(Madeira)-(9760)	1	[{"added": {}}]	22	1
2522	2026-07-23 16:31:52.029966-03	1380	1380 - (2026-07-23)-(IPC)-(Big Bag)-(8530)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
2523	2026-07-23 16:37:45.112969-03	1382	1382 - (2026-07-23)-(FLSmidth)-(Madeira)-(420)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2524	2026-07-23 17:13:09.690072-03	1383	1383 - (2026-07-23)-(OZ - Antas Norte)-(Misto)-(13130)	1	[{"added": {}}]	22	1
2525	2026-07-23 17:14:01.05612-03	1385	1385 - (2026-07-23)-(OZ - Antas Norte)-(Papelão)-(1)	1	[{"added": {}}]	22	1
2526	2026-07-23 17:37:24.238909-03	1386	1386 - (2026-07-23)-(OZ - Pedra Branca)-(Misto de CSAO)-(840)	1	[{"added": {}}]	22	1
2527	2026-07-23 17:41:40.346809-03	1383	1383 - (2026-07-23)-(OZ - Antas Norte)-(Misto)-(450)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2528	2026-07-23 17:41:49.73545-03	1385	1385 - (2026-07-23)-(OZ - Antas Norte)-(Papelão)-(100)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
2529	2026-07-27 09:01:45.093609-03	1387	1387 - (2026-07-27)-(Canopus Veículos)-(Misto)-(12770)	1	[{"added": {}}]	22	1
2530	2026-07-27 09:05:13.701255-03	1387	1387 - (2026-07-27)-(Canopus Veículos)-(Misto)-(460)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2531	2026-07-27 09:36:31.754203-03	80	Taylor	1	[{"added": {}}]	20	1
2532	2026-07-27 09:37:03.297714-03	1388	1388 - (2026-07-27)-(VIX Ambiental)-(Misto de Perigosos)-(14980)	1	[{"added": {}}]	22	1
2533	2026-07-27 09:43:44.554945-03	1389	1389 - (2026-07-27)-(Vale - Mina de Carajás)-(Plástico Rígido)-(750)	1	[{"added": {}}]	22	1
2534	2026-07-27 09:53:50.338896-03	1335	1335 - (2026-04-24)-(Vale - Mina de Carajás)-(Plástico Rígido)-(2180)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2535	2026-07-27 10:01:05.645028-03	1335	1335 - (2026-04-24)-(Vale - Mina de Carajás)-(Plástico Rígido)-(21790)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2536	2026-07-27 10:06:41.641676-03	1335	1335 - (2026-04-24)-(Vale - Mina de Carajás)-(Plástico Rígido)-(2180)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2537	2026-07-27 10:29:39.999458-03	1390	1390 - (2026-07-27)-(Plangecon)-(Plástico)-(10560)	1	[{"added": {}}]	22	1
2538	2026-07-27 10:31:01.651988-03	1390	1390 - (2026-07-27)-(Plangecon)-(Plástico)-(10560)	2	[{"changed": {"fields": ["Os"]}}]	22	1
2539	2026-07-27 10:35:38.760903-03	1391	1391 - (2026-07-27)-(Plangecon)-(Madeira)-(10080)	1	[{"added": {}}]	22	1
2540	2026-07-27 11:08:22.705649-03	1391	1391 - (2026-07-27)-(Plangecon)-(Madeira)-(630)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2541	2026-07-27 11:08:32.556977-03	1390	1390 - (2026-07-27)-(Plangecon)-(Plástico)-(710)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2542	2026-07-27 11:09:09.084746-03	1390	1390 - (2026-07-27)-(Plangecon)-(Plástico)-(80)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2543	2026-07-27 15:40:07.10709-03	1392	1392 - (2026-07-27)-(Sotreq - Parauapebas)-(Madeira)-(15180)	1	[{"added": {}}]	22	1
2544	2026-07-27 16:03:38.709047-03	1392	1392 - (2026-07-27)-(Sotreq - Parauapebas)-(Madeira)-(1450)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2545	2026-07-27 17:02:59.498658-03	1393	1393 - (2026-07-27)-(Civil Master)-(Misto)-(880)	1	[{"added": {}}]	22	1
2546	2026-07-28 08:48:18.034092-03	1394	1394 - (2026-07-28)-(Vale - Mina de Carajás)-(Plástico Rígido)-(26780)	1	[{"added": {}}]	22	1
2547	2026-07-28 08:51:46.341696-03	1395	1395 - (2026-07-28)-(Leopel)-(Papelão)-(None)	1	[{"added": {}}]	22	1
2548	2026-07-28 09:49:09.824442-03	1396	1396 - (2026-07-28)-(Cerâmica Carajás)-(Cavaco)-(25840)	1	[{"added": {}}]	22	1
2549	2026-07-28 09:51:18.807215-03	1394	1394 - (2026-07-28)-(Vale - Mina de Carajás)-(Plástico Rígido)-(3310)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2550	2026-07-28 10:00:00.213814-03	79	Vale - Açaílandia	1	[{"added": {}}]	19	1
2551	2026-07-28 10:00:17.893084-03	79	Vale - Açaílândia	2	[{"changed": {"fields": ["Nome fantasia"]}}]	19	1
2552	2026-07-28 10:00:27.042364-03	1394	1394 - (2026-07-28)-(Vale - Açaílândia)-(Plástico Rígido)-(3310)	2	[{"changed": {"fields": ["Cliente", "Placa"]}}]	22	1
2553	2026-07-28 11:00:00.411156-03	1397	1397 - (2026-07-28)-(Armac)-(Misto de CSAO)-(9060)	1	[{"added": {}}]	22	1
2554	2026-07-28 11:01:01.937941-03	1398	1398 - (2026-07-28)-(Geosol)-(Misto)-(11140)	1	[{"added": {}}]	22	1
2555	2026-07-28 11:22:50.10391-03	1397	1397 - (2026-07-28)-(Armac)-(Misto de CSAO)-(3550)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2556	2026-07-28 11:31:16.560908-03	81	João M. F. Fernandes	1	[{"added": {}}]	20	1
2557	2026-07-28 11:31:59.756618-03	70	IYX1H98	1	[{"added": {}}]	26	1
2558	2026-07-28 11:32:11.575529-03	1395	1395 - (2026-07-28)-(Leopel)-(Papelão)-(None)	2	[{"changed": {"fields": ["Motorista", "Placa"]}}]	22	1
2559	2026-07-28 11:44:15.410395-03	1398	1398 - (2026-07-28)-(Geosol)-(Misto)-(980)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2560	2026-07-28 13:59:17.231048-03	1395	1395 - (2026-07-28)-(Leopel)-(Papelão)-(18420)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2561	2026-07-28 14:25:00.251894-03	1399	1399 - (2026-07-28)-(Armac)-(Misto de CSAO)-(11400)	1	[{"added": {}}]	22	1
2562	2026-07-28 14:47:39.555062-03	1399	1399 - (2026-07-28)-(Armac)-(Misto de CSAO)-(6310)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2563	2026-07-28 14:50:36.857772-03	1400	1400 - (2026-07-28)-(Vale - Mina de Carajás)-(Plástico Maleável)-(2290)	1	[{"added": {}}]	22	1
2564	2026-07-28 14:58:43.918209-03	1401	1401 - (2026-07-28)-(Vale - Mina de Carajás)-(Plástico Rígido)-(25280)	1	[{"added": {}}]	22	1
2565	2026-07-28 15:01:05.410938-03	1399	1399 - (2026-07-28)-(Armac)-(Misto de CSAO)-(5890)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2566	2026-07-28 15:08:00.865572-03	1401	1401 - (2026-07-28)-(Vale - Mina de Carajás)-(Plástico Rígido)-(4190)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2567	2026-07-28 15:36:18.230933-03	1402	1402 - (2026-07-28)-(Condomínio Nova Vida)-(Misto)-(10250)	1	[{"added": {}}]	22	1
2568	2026-07-28 15:45:06.940673-03	1402	1402 - (2026-07-28)-(Condomínio Nova Vida)-(Misto)-(820)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2569	2026-07-28 17:14:16.901542-03	1403	1403 - (2026-07-28)-(Geosol)-(Misto de Perigosos)-(7670)	1	[{"added": {}}]	22	1
2570	2026-07-28 17:15:57.455738-03	1404	1404 - (2026-07-28)-(Votorantim)-(Cavaco)-(26880)	1	[{"added": {}}]	22	1
2571	2026-07-28 17:16:11.884574-03	1404	1404 - (2026-07-28)-(Votorantim)-(Cavaco)-(26880)	2	[{"changed": {"fields": ["Respons\\u00e1vel"]}}]	22	1
2572	2026-07-28 17:37:50.734682-03	1403	1403 - (2026-07-28)-(Geosol)-(Misto de Perigosos)-(440)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2573	2026-07-28 17:44:17.825726-03	1403	1403 - (2026-07-28)-(Geosol)-(Misto de Perigosos)-(580)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2574	2026-07-28 17:51:47.990029-03	1405	1405 - (2026-07-28)-(Armac)-(Misto de CSAO)-(5970)	1	[{"added": {}}]	22	1
2575	2026-07-28 18:10:14.019344-03	1406	1406 - (2026-07-28)-(Frigol)-(Cinzas)-(7820)	1	[{"added": {}}]	22	1
2576	2026-07-28 18:25:44.177283-03	1407	1407 - (2026-07-28)-(Frigol)-(Plástico)-(2660)	1	[{"added": {}}]	22	1
2577	2026-07-29 08:32:19.131258-03	1408	1408 - (2026-07-29)-(Vale - S11D)-(Madeira)-(14140)	1	[{"added": {}}]	22	1
2578	2026-07-29 08:35:33.958409-03	1409	1409 - (2026-07-29)-(Vale - S11D)-(Papelão)-(30400)	1	[{"added": {}}]	22	1
2579	2026-07-29 08:48:31.064354-03	1408	1408 - (2026-07-29)-(Vale - Salobo)-(Madeira)-(14140)	2	[{"changed": {"fields": ["Cliente"]}}]	22	1
2580	2026-07-29 08:59:08.611873-03	1408	1408 - (2026-07-29)-(Vale - Salobo)-(Madeira)-(1210)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2581	2026-07-29 09:18:30.450506-03	1409	1409 - (2026-07-29)-(Vale - S11D)-(Papelão)-(7020)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2582	2026-07-29 14:15:58.460806-03	1410	1410 - (2026-07-29)-(Armac)-(Misto de CSAO)-(3850)	1	[{"added": {}}]	22	1
2583	2026-07-29 14:51:45.575338-03	1411	1411 - (2026-07-29)-(Vale - Mina de Carajás)-(Papelão)-(24760)	1	[{"added": {}}]	22	1
2584	2026-07-29 15:31:22.425714-03	1411	1411 - (2026-07-29)-(Vale - Mina de Carajás)-(Papelão)-(3830)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2585	2026-07-29 16:40:10.430407-03	1412	1412 - (2026-07-29)-(OZ - Antas Norte)-(Misto)-(13870)	1	[{"added": {}}]	22	1
2586	2026-07-29 16:45:39.954296-03	1412	1412 - (2026-07-29)-(OZ - Antas Norte)-(Misto)-(770)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2587	2026-07-29 16:48:33.229112-03	1413	1413 - (2026-07-29)-(Ômega Service)-(Misto de Perigosos)-(6230)	1	[{"added": {}}]	22	1
2588	2026-07-29 16:58:43.674045-03	1414	1414 - (2026-07-29)-(OZ - Pedra Branca)-(Misto de Perigosos)-(9300)	1	[{"added": {}}]	22	1
2589	2026-07-29 17:03:04.110276-03	1413	1413 - (2026-07-29)-(Ômega Service)-(Misto de Perigosos)-(870)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2590	2026-07-29 17:59:28.042741-03	1414	1414 - (2026-07-29)-(OZ - Pedra Branca)-(Misto de Perigosos)-(2160)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2591	2026-07-30 09:02:50.312351-03	1415	1415 - (2026-07-30)-(Votorantim)-(Cavaco)-(26730)	1	[{"added": {}}]	22	1
2592	2026-07-30 09:28:55.237137-03	1416	1416 - (2026-07-30)-(Vale - Mina de Carajás)-(Papelão)-(20010)	1	[{"added": {}}]	22	1
2593	2026-07-30 09:50:26.567115-03	1416	1416 - (2026-07-30)-(Vale - Mina de Carajás)-(Papelão)-(2480)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2594	2026-07-30 16:33:25.584256-03	1417	1417 - (2026-07-30)-(Sotreq - Canaã)-(Papelão)-(6170)	1	[{"added": {}}]	22	1
2595	2026-07-30 16:51:35.741326-03	1417	1417 - (2026-07-30)-(Sotreq - Canaã)-(Papelão)-(240)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2596	2026-07-30 16:52:30.257501-03	1418	1418 - (2026-07-30)-(Sotreq - Canaã)-(Plástico)-(5930)	1	[{"added": {}}]	22	1
2597	2026-07-30 16:52:39.453333-03	1418	1418 - (2026-07-30)-(Sotreq - Canaã)-(Plástico)-(5930)	2	[{"changed": {"fields": ["Os"]}}]	22	1
2598	2026-07-30 17:00:17.386416-03	1418	1418 - (2026-07-30)-(Sotreq - Canaã)-(Plástico)-(80)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2599	2026-07-30 17:01:14.923235-03	1419	1419 - (2026-07-30)-(Sotreq - Canaã)-(Misto)-(5850)	1	[{"added": {}}]	22	1
2600	2026-07-30 17:19:15.56047-03	1419	1419 - (2026-07-30)-(Sotreq - Canaã)-(Misto)-(230)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2601	2026-07-30 17:20:27.665474-03	1420	1420 - (2026-07-30)-(Sotreq - Canaã)-(Madeira)-(5620)	1	[{"added": {}}]	22	1
2602	2026-07-30 17:52:27.23481-03	1420	1420 - (2026-07-30)-(Sotreq - Canaã)-(Madeira)-(600)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2603	2026-07-31 08:35:25.341112-03	1421	1421 - (2026-07-31)-(Vale - Serra Leste)-(Papelão)-(15360)	1	[{"added": {}}]	22	1
2604	2026-07-31 08:39:27.921966-03	1422	1422 - (2026-07-31)-(Vale - Mina de Carajás)-(Plástico Maleável)-(1)	1	[{"added": {}}]	22	1
2605	2026-07-31 08:49:28.566785-03	1421	1421 - (2026-07-31)-(Vale - Serra Leste)-(Papelão)-(1430)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2606	2026-07-31 09:21:34.045514-03	1422	1422 - (2026-07-31)-(Vale - Mina de Carajás)-(Plástico Maleável)-(None)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
2607	2026-07-31 09:22:49.117715-03	1422	1422 - (2026-07-31)-(Vale - Mina de Carajás)-(Plástico Maleável)-(2200)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2608	2026-07-31 09:24:43.087231-03	1423	1423 - (2026-07-31)-(Cerâmica Carajás)-(Cavaco)-(25720)	1	[{"added": {}}]	22	1
2609	2026-07-31 09:27:04.954788-03	1424	1424 - (2026-07-31)-(Sotreq - Parauapebas)-(Madeira)-(15650)	1	[{"added": {}}]	22	1
2610	2026-07-31 09:51:03.986042-03	1424	1424 - (2026-07-31)-(Sotreq - Parauapebas)-(Madeira)-(2070)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2611	2026-07-31 11:26:06.217547-03	1425	1425 - (2026-07-31)-(Tecnoloc)-(Misto de Perigosos)-(550)	1	[{"added": {}}]	22	1
2612	2026-07-31 15:14:48.080627-03	1426	1426 - (2026-07-31)-(Vale - Mina de Carajás)-(Plástico Rígido)-(18470)	1	[{"added": {}}]	22	1
2613	2026-07-31 15:42:00.377136-03	1427	1427 - (2026-07-31)-(Vale - S11D)-(Orgânico)-(24030)	1	[{"added": {}}]	22	1
2614	2026-07-31 15:43:32.671821-03	1426	1426 - (2026-07-31)-(Vale - Mina de Carajás)-(Plástico Rígido)-(1040)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2615	2026-08-03 14:54:53.310281-03	1428	1428 - (2026-08-03)-(Reuse)-(Plástico)-(1630)	1	[{"added": {}}]	22	1
2616	2026-08-03 15:21:53.561435-03	1429	1429 - (2026-08-03)-(Aena)-(Misto)-(740)	1	[{"added": {}}]	22	1
2617	2026-08-03 15:55:37.937446-03	1430	1430 - (2026-08-03)-(Plangecon)-(Misto de Perigosos)-(460)	1	[{"added": {}}]	22	1
2618	2026-08-04 08:42:22.078344-03	1431	1431 - (2026-08-04)-(Geosol)-(Misto de Perigosos)-(740)	1	[{"added": {}}]	22	1
2619	2026-08-04 08:42:45.21716-03	1432	1432 - (2026-08-04)-(Geosol)-(Misto de CSAO)-(2670)	1	[{"added": {}}]	22	1
2620	2026-08-04 08:47:04.385051-03	71	JJU6398	1	[{"added": {}}]	26	1
2621	2026-08-04 09:04:24.176063-03	1433	1433 - (2026-08-04)-(Leopel)-(Papelão)-(None)	1	[{"added": {}}]	22	1
2622	2026-08-04 10:36:45.224099-03	1434	1434 - (2026-08-04)-(Geominas)-(Plástico)-(210)	1	[{"added": {}}]	22	1
2623	2026-08-04 10:37:15.462666-03	1435	1435 - (2026-08-04)-(Geominas)-(Misto de Perigosos)-(850)	1	[{"added": {}}]	22	1
2624	2026-08-04 11:33:23.558054-03	1433	1433 - (2026-08-04)-(Leopel)-(Papelão)-(18830)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2625	2026-08-04 11:42:09.494257-03	82	Wellington P. da Silva	1	[{"added": {}}]	20	1
2626	2026-08-04 11:42:12.581353-03	1433	1433 - (2026-08-04)-(Leopel)-(Papelão)-(18830)	2	[{"changed": {"fields": ["Motorista"]}}]	22	1
2627	2026-08-04 11:59:18.545729-03	1436	1436 - (2026-08-04)-(Condomínio Nova Vida)-(Misto)-(670)	1	[{"added": {}}]	22	1
2628	2026-08-04 12:00:33.1772-03	1437	1437 - (2026-08-04)-(Epiroc)-(Papelão)-(10320)	1	[{"added": {}}]	22	1
2629	2026-08-04 14:17:42.196506-03	80	PCP Barbosa Construção Civil e Montagem Eletromecânica LTDA	1	[{"added": {}}]	19	1
2630	2026-08-04 14:17:57.589812-03	80	PCP Barbosa	2	[{"changed": {"fields": ["Raz\\u00e3o social", "Nome fantasia"]}}]	19	1
2631	2026-08-04 14:18:50.651207-03	72	RCX3C88	1	[{"added": {}}]	26	1
2632	2026-08-04 14:19:13.018401-03	1438	1438 - (2026-08-04)-(PCP Barbosa)-(Misto)-(120)	1	[{"added": {}}]	22	1
2633	2026-08-04 15:45:20.657993-03	1439	1439 - (2026-08-04)-(Vale - Mina de Carajás)-(Plástico Rígido)-(22220)	1	[{"added": {}}]	22	1
2634	2026-08-04 15:49:19.917154-03	1437	1437 - (2026-08-04)-(Epiroc)-(Papelão)-(80)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2635	2026-08-04 15:55:27.943242-03	1439	1439 - (2026-08-04)-(Vale - Mina de Carajás)-(Plástico Rígido)-(2120)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2636	2026-08-04 16:09:10.703252-03	1440	1440 - (2026-08-04)-(Vale - Mina de Carajás)-(Plástico Rígido)-(2)	1	[{"added": {}}]	22	1
2637	2026-08-04 16:37:31.710112-03	1440	1440 - (2026-08-04)-(Vale - Mina de Carajás)-(Plástico Rígido)-(740)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
2638	2026-08-04 16:50:48.673247-03	1441	1441 - (2026-08-04)-(Votorantim)-(Cavaco)-(28410)	1	[{"added": {}}]	22	1
2639	2026-08-04 18:02:14.568636-03	1442	1442 - (2026-08-04)-(Litucera)-(Misto)-(11640)	1	[{"added": {}}]	22	1
2640	2026-08-05 08:18:23.606943-03	1443	1443 - (2026-08-05)-(OZ - Pedra Branca)-(Misto de CSAO)-(14610)	1	[{"added": {}}]	22	1
2641	2026-08-05 08:41:58.081578-03	1444	1444 - (2026-08-05)-(Vale - S11D)-(Plástico)-(25490)	1	[{"added": {}}]	22	1
2642	2026-08-05 08:42:03.348341-03	1444	1444 - (2026-08-05)-(Vale - S11D)-(Plástico)-(25490)	2	[{"changed": {"fields": ["Respons\\u00e1vel", "Entrada"]}}]	22	1
2643	2026-08-05 09:55:30.791597-03	1443	1443 - (2026-08-05)-(OZ - Pedra Branca)-(Misto de CSAO)-(7890)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2644	2026-08-05 10:31:14.720936-03	1444	1444 - (2026-08-05)-(Vale - S11D)-(Plástico)-(4010)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2645	2026-08-05 11:23:55.377302-03	81	Foraco	1	[{"added": {}}]	19	1
2646	2026-08-05 11:24:23.699525-03	1445	1445 - (2026-08-05)-(Foraco)-(Misto)-(9880)	1	[{"added": {}}]	22	1
2647	2026-08-05 11:52:57.288542-03	1446	1446 - (2026-08-05)-(FLSmidth)-(Misto de Perigosos)-(1570)	1	[{"added": {}}]	22	1
2648	2026-08-05 14:42:05.587941-03	1445	1445 - (2026-08-05)-(Foraco)-(Misto)-(310)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2649	2026-08-06 08:54:21.681032-03	1447	1447 - (2026-08-06)-(Votorantim)-(Cavaco)-(29040)	1	[{"added": {}}]	22	1
2650	2026-08-06 08:58:04.045661-03	1448	1448 - (2026-08-06)-(Vale - Mina de Carajás)-(Plástico)-(21550)	1	[{"added": {}}]	22	1
2651	2026-08-06 09:00:12.716746-03	1449	1449 - (2026-08-06)-(Vale - Mina de Carajás)-(Cavaco)-(29040)	1	[{"added": {}}]	22	1
2652	2026-08-06 09:00:28.484878-03	1449	1449 - (2026-08-06)-(Vale - Mina de Carajás)-(Papelão)-(2)	2	[{"changed": {"fields": ["Res\\u00edduo", "Pb", "Tara"]}}]	22	1
2653	2026-08-06 09:00:32.603163-03	1447	1447 - (2026-08-06)-(Votorantim)-(Cavaco)-(29040)	2	[{"changed": {"fields": ["Entrada"]}}]	22	1
2654	2026-08-06 09:23:59.9157-03	1448	1448 - (2026-08-06)-(Vale - Mina de Carajás)-(Plástico)-(4300)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2655	2026-08-06 09:28:10.226077-03	1449	1449 - (2026-08-06)-(Vale - Mina de Carajás)-(Papelão)-(22260)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2656	2026-08-06 09:35:43.323119-03	1450	1450 - (2026-08-06)-(Vale - Mina de Carajás)-(Plástico Rígido)-(14340)	1	[{"added": {}}]	22	1
2657	2026-08-06 09:35:49.395322-03	1449	1449 - (2026-08-06)-(Vale - Mina de Carajás)-(Papelão)-(20260)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2658	2026-08-06 09:35:55.678945-03	1449	1449 - (2026-08-06)-(Vale - Mina de Carajás)-(Papelão)-(2260)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2659	2026-08-06 09:36:04.471229-03	1448	1448 - (2026-08-06)-(Vale - Mina de Carajás)-(Plástico Maleável)-(4300)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
2660	2026-08-06 09:38:57.33485-03	1450	1450 - (2026-08-06)-(Vale - Serra Leste)-(Plástico Rígido)-(14340)	2	[{"changed": {"fields": ["Cliente"]}}]	22	1
2661	2026-08-06 09:44:28.41348-03	1450	1450 - (2026-08-06)-(Vale - Serra Leste)-(Plástico Rígido)-(950)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2662	2026-08-06 10:18:36.882741-03	1451	1451 - (2026-08-06)-(Canopus Veículos)-(Misto)-(9700)	1	[{"added": {}}]	22	1
2663	2026-08-06 10:18:45.951649-03	1451	1451 - (2026-08-06)-(Canopus Veículos)-(Misto)-(9700)	2	[]	22	1
2664	2026-08-06 10:18:54.545245-03	1451	1451 - (2026-08-06)-(Canopus Veículos)-(Misto)-(9700)	2	[{"changed": {"fields": ["Entrada"]}}]	22	1
2665	2026-08-06 10:59:29.153533-03	1452	1452 - (2026-08-06)-(VIX Ambiental)-(Misto de Perigosos)-(13270)	1	[{"added": {}}]	22	1
2666	2026-08-06 11:27:21.741803-03	1453	1453 - (2026-08-06)-(Intertek)-(Misto)-(11500)	1	[{"added": {}}]	22	1
2667	2026-08-06 14:33:41.878687-03	1453	1453 - (2026-08-06)-(Intertek)-(Misto)-(2130)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2668	2026-08-06 14:40:45.476107-03	1451	1451 - (2026-08-06)-(Canopus Veículos)-(Misto)-(281)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2669	2026-08-10 10:42:46.7421-03	1454	1454 - (2026-08-10)-(Sandvik)-(Papelão)-(140)	1	[{"added": {}}]	22	1
2670	2026-08-10 10:53:21.694866-03	1455	1455 - (2026-08-10)-(Sandvik)-(Madeira)-(10440)	1	[{"added": {}}]	22	1
2671	2026-08-10 11:05:32.116561-03	83	Luiz J. P. da Silva	1	[{"added": {}}]	20	1
2672	2026-08-10 11:06:37.558157-03	73	KEI6B53	1	[{"added": {}}]	26	1
2673	2026-08-10 11:09:04.624176-03	1456	1456 - (2026-08-10)-(VS-10)-(Plástico)-(None)	1	[{"added": {}}]	22	1
2674	2026-08-10 11:23:21.78717-03	1455	1455 - (2026-08-10)-(Sandvik)-(Madeira)-(550)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2675	2026-08-10 11:29:08.17387-03	82	SL8 RECICLAGEM	1	[{"added": {}}]	19	1
2676	2026-08-10 11:29:15.005928-03	1456	1456 - (2026-08-10)-(SL8 RECICLAGEM)-(Plástico)-(None)	2	[{"changed": {"fields": ["Cliente"]}}]	22	1
2677	2026-08-10 14:40:01.442016-03	1457	1457 - (2026-08-10)-(Sucatem)-(Madeira)-(4780)	1	[{"added": {}}]	22	1
2678	2026-08-10 15:03:59.741537-03	1457	1457 - (2026-08-10)-(Sucatem)-(Madeira)-(1400)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2679	2026-08-10 15:27:20.160973-03	1458	1458 - (2026-08-10)-(Sotreq - Parauapebas)-(Madeira)-(1500)	1	[{"added": {}}]	22	1
2680	2026-08-10 15:45:29.046331-03	1456	1456 - (2026-08-10)-(SL8 RECICLAGEM)-(Plástico)-(8670)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2681	2026-08-10 15:53:46.414105-03	1459	1459 - (2026-08-10)-(SL8 RECICLAGEM)-(Plástico)-(None)	1	[{"added": {}}]	22	1
2682	2026-08-10 15:56:41.474691-03	82	SL8 Reciclagem	2	[{"changed": {"fields": ["Raz\\u00e3o social", "Nome fantasia"]}}]	19	1
2683	2026-08-10 16:06:46.461921-03	1460	1460 - (2026-08-10)-(OZ - Antas Norte)-(Misto de Perigosos)-(7590)	1	[{"added": {}}]	22	1
2684	2026-08-10 16:18:28.856462-03	1461	1461 - (2026-08-10)-(Tecnogera)-(Misto)-(5840)	1	[{"added": {}}]	22	1
2685	2026-08-10 16:25:53.017582-03	1462	1462 - (2026-08-10)-(Esco)-(RCC)-(13400)	1	[{"added": {}}]	22	1
2686	2026-08-10 16:26:42.513742-03	1463	1463 - (2026-08-10)-(Esco)-(Misto)-(1)	1	[{"added": {}}]	22	1
2687	2026-08-10 16:29:34.624242-03	1464	1464 - (2026-08-10)-(OZ - Antas Norte)-(Misto)-(13420)	1	[{"added": {}}]	22	1
2688	2026-08-10 16:44:59.99023-03	1460	1460 - (2026-08-10)-(OZ - Antas Norte)-(Misto de Perigosos)-(780)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2689	2026-08-10 16:46:02.648613-03	1461	1461 - (2026-08-10)-(Tecnogera)-(Misto)-(60)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2690	2026-08-10 16:47:39.071511-03	1462	1462 - (2026-08-10)-(Esco)-(RCC)-(3250)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2691	2026-08-10 16:47:49.854747-03	1463	1463 - (2026-08-10)-(Esco)-(Misto)-(10150)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2692	2026-08-10 16:49:10.358988-03	1464	1464 - (2026-08-10)-(OZ - Antas Norte)-(Misto)-(450)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2693	2026-08-10 17:13:47.037322-03	1463	1463 - (2026-08-10)-(Esco)-(Misto)-(390)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2694	2026-08-10 18:12:37.258761-03	1459	1459 - (2026-08-10)-(SL8 Reciclagem)-(Plástico)-(3150)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2695	2026-08-11 08:30:34.656423-03	1465	1465 - (2026-08-11)-(Cerâmica Carajás)-(Cavaco)-(25330)	1	[{"added": {}}]	22	1
2696	2026-08-11 09:14:49.620657-03	1466	1466 - (2026-08-11)-(Vale - Serra Leste)-(Papelão)-(14790)	1	[{"added": {}}]	22	1
2697	2026-08-11 09:49:04.786667-03	1466	1466 - (2026-08-11)-(Vale - Serra Leste)-(Papelão)-(790)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2698	2026-08-11 10:01:27.699531-03	1467	1467 - (2026-08-11)-(Sotreq - Parauapebas)-(Misto de CSAO)-(4120)	1	[{"added": {}}]	22	1
2699	2026-08-11 11:46:21.288123-03	1468	1468 - (2026-08-11)-(Sotreq - Parauapebas)-(Misto de CSAO)-(5020)	1	[{"added": {}}]	22	1
2700	2026-08-11 15:13:12.311139-03	1469	1469 - (2026-08-11)-(Cerâmica Carajás)-(Cavaco)-(27120)	1	[{"added": {}}]	22	1
2701	2026-08-11 16:32:10.28526-03	1470	1470 - (2026-08-11)-(Vale - Mina de Carajás)-(Papelão)-(21520)	1	[{"added": {}}]	22	1
2702	2026-08-11 16:45:09.864609-03	1471	1471 - (2026-08-11)-(Condomínio Nova Vida)-(Misto)-(11320)	1	[{"added": {}}]	22	1
2703	2026-08-11 16:45:39.969259-03	1472	1472 - (2026-08-11)-(CKTR)-(Misto)-(1)	1	[{"added": {}}]	22	1
2704	2026-08-11 16:53:50.416916-03	1470	1470 - (2026-08-11)-(Vale - Mina de Carajás)-(Papelão)-(1720)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2705	2026-08-11 16:57:37.042054-03	1471	1471 - (2026-08-11)-(Condomínio Nova Vida)-(Misto)-(750)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2706	2026-08-11 17:22:25.50501-03	1472	1472 - (2026-08-11)-(CKTR)-(Misto)-(580)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
2707	2026-08-12 09:05:29.280201-03	1473	1473 - (2026-08-12)-(Vale - S11D)-(Plástico)-(25310)	1	[{"added": {}}]	22	1
2708	2026-08-12 09:22:23.712248-03	1474	1474 - (2026-08-12)-(Vale - Mina de Carajás)-(Papelão)-(19490)	1	[{"added": {}}]	22	1
2709	2026-08-12 09:33:53.455623-03	1474	1474 - (2026-08-12)-(Vale - Mina de Carajás)-(Papelão)-(1850)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2710	2026-08-12 10:19:00.287999-03	1473	1473 - (2026-08-12)-(Vale - S11D)-(Plástico)-(3300)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2711	2026-08-12 15:25:37.189369-03	1475	1475 - (2026-08-12)-(Vale - Mina de Carajás)-(Plástico)-(21810)	1	[{"added": {}}]	22	1
2712	2026-08-12 15:38:09.764513-03	1475	1475 - (2026-08-12)-(Vale - Mina de Carajás)-(Plástico)-(2050)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2713	2026-08-13 08:03:28.366223-03	1476	1476 - (2026-08-13)-(Vale - Mina de Carajás)-(Sucata Metálica Ferrosa)-(18520)	1	[{"added": {}}]	22	1
2714	2026-08-13 08:42:33.245711-03	1477	1477 - (2026-08-13)-(Votorantim)-(Cavaco)-(32020)	1	[{"added": {}}]	22	1
2715	2026-08-13 08:46:51.155128-03	1478	1478 - (2026-08-13)-(Vale - Mina de Carajás)-(Papelão)-(20240)	1	[{"added": {}}]	22	1
2716	2026-08-13 08:51:12.133591-03	1479	1479 - (2026-08-13)-(OZ - Pedra Branca)-(Papelão)-(9810)	1	[{"added": {}}]	22	1
2717	2026-08-13 08:55:45.564758-03	1479	1479 - (2026-08-13)-(OZ - Pedra Branca)-(Papelão)-(1060)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2718	2026-08-13 09:00:04.687472-03	1479	1479 - (2026-08-13)-(OZ - Pedra Branca)-(Misto de Perigosos)-(1440)	2	[{"changed": {"fields": ["Res\\u00edduo", "Pb", "Tara"]}}]	22	1
2719	2026-08-13 09:00:34.516919-03	1479	1479 - (2026-08-13)-(OZ - Pedra Branca)-(Papelão)-(1060)	2	[{"changed": {"fields": ["Res\\u00edduo", "Pb", "Tara"]}}]	22	1
2720	2026-08-13 09:01:09.900669-03	1480	1480 - (2026-08-13)-(OZ - Pedra Branca)-(Misto de Perigosos)-(1440)	1	[{"added": {}}]	22	1
2721	2026-08-13 09:07:04.621449-03	1478	1478 - (2026-08-13)-(Vale - Mina de Carajás)-(Papelão)-(2670)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2722	2026-08-13 10:57:04.855728-03	1481	1481 - (2026-08-13)-(Plangecon)-(Misto de Perigosos)-(500)	1	[{"added": {}}]	22	1
2723	2026-08-13 14:38:22.410707-03	1482	1482 - (2026-08-13)-(Sotreq - Canaã)-(Plástico)-(110)	1	[{"added": {}}]	22	1
2724	2026-08-13 14:48:40.548996-03	1483	1483 - (2026-08-13)-(Sotreq - Canaã)-(Madeira)-(13690)	1	[{"added": {}}]	22	1
2725	2026-08-13 14:58:03.761417-03	1484	1484 - (2026-08-13)-(Vale - Mina de Carajás)-(Plástico)-(1)	1	[{"added": {}}]	22	1
2726	2026-08-13 15:00:20.278246-03	1484	1484 - (2026-08-13)-(Vale - Mina de Carajás)-(Plástico)-(18150)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2727	2026-08-13 15:14:14.164586-03	1485	1485 - (2026-08-13)-(Litucera)-(Misto de Perigosos)-(15800)	1	[{"added": {}}]	22	1
2728	2026-08-13 15:15:59.624188-03	1486	1486 - (2026-08-13)-(Sotreq - Canaã)-(Misto)-(340)	1	[{"added": {}}]	22	1
2729	2026-08-13 15:16:34.293885-03	1484	1484 - (2026-08-13)-(Vale - Mina de Carajás)-(Plástico)-(640)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2730	2026-08-13 15:21:27.942537-03	1487	1487 - (2026-08-13)-(Vale - Mina de Carajás)-(Papelão)-(21170)	1	[{"added": {}}]	22	1
2731	2026-08-13 15:26:45.122648-03	1488	1488 - (2026-08-13)-(Sotreq - Canaã)-(Sucata Metálica Ferrosa)-(40)	1	[{"added": {}}]	22	1
2732	2026-08-13 15:32:38.627544-03	1483	1483 - (2026-08-13)-(Sotreq - Canaã)-(Madeira)-(840)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2733	2026-08-13 15:38:28.807262-03	1487	1487 - (2026-08-13)-(Vale - Mina de Carajás)-(Papelão)-(1490)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2734	2026-08-13 16:02:30.577938-03	1489	1489 - (2026-08-13)-(VIX Ambiental)-(Misto de Perigosos)-(13010)	1	[{"added": {}}]	22	1
2735	2026-08-13 16:35:42.06206-03	1490	1490 - (2026-08-13)-(Esco)-(RCC)-(18140)	1	[{"added": {}}]	22	1
2736	2026-08-13 16:50:40.338079-03	1491	1491 - (2026-08-13)-(Vale - S11D)-(Papelão)-(28690)	1	[{"added": {}}]	22	1
2737	2026-08-13 16:52:06.384579-03	1490	1490 - (2026-08-13)-(Esco)-(RCC)-(5560)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2738	2026-08-13 17:13:06.822041-03	1492	1492 - (2026-08-13)-(Canopus Veículos)-(Papelão)-(10250)	1	[{"added": {}}]	22	1
2739	2026-08-13 17:13:49.181243-03	1493	1493 - (2026-08-13)-(Epiroc)-(Papelão)-(9)	1	[{"added": {}}]	22	1
2740	2026-08-13 17:32:30.100101-03	1494	1494 - (2026-08-13)-(Vale - Salobo)-(Madeira)-(14400)	1	[{"added": {}}]	22	1
2741	2026-08-13 17:33:56.944246-03	1495	1495 - (2026-08-13)-(OZ - Pedra Branca)-(Madeira)-(18130)	1	[{"added": {}}]	22	1
2742	2026-08-13 17:35:38.00684-03	1496	1496 - (2026-08-13)-(OZ - Pedra Branca)-(Sucata Metálica Ferrosa)-(27750)	1	[{"added": {}}]	22	1
2743	2026-08-13 17:35:47.186045-03	1495	1495 - (2026-08-13)-(OZ - Pedra Branca)-(Madeira)-(18130)	2	[{"changed": {"fields": ["Os"]}}]	22	1
2744	2026-08-13 17:36:25.860072-03	1492	1492 - (2026-08-13)-(Canopus Veículos)-(Papelão)-(150)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2745	2026-08-13 17:36:34.980663-03	1493	1493 - (2026-08-13)-(Epiroc)-(Papelão)-(10100)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2746	2026-08-13 17:37:56.822385-03	1491	1491 - (2026-08-13)-(Vale - S11D)-(Papelão)-(5540)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2747	2026-08-13 17:52:38.665925-03	1494	1494 - (2026-08-13)-(Vale - Salobo)-(Madeira)-(520)	2	[{"changed": {"fields": ["Tara", "Adi\\u00e7\\u00e3o"]}}]	22	1
2748	2026-08-13 17:52:50.113547-03	1493	1493 - (2026-08-13)-(Epiroc)-(Papelão)-(160)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2749	2026-08-13 17:59:37.203149-03	1496	1496 - (2026-08-13)-(OZ - Pedra Branca)-(Sucata Metálica Ferrosa)-(14340)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2750	2026-08-13 18:03:41.121643-03	1495	1495 - (2026-08-13)-(OZ - Pedra Branca)-(Madeira)-(2030)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2751	2026-08-14 08:58:51.571304-03	84	Thalisson	1	[{"added": {}}]	20	1
2752	2026-08-14 09:00:43.461255-03	1497	1497 - (2026-08-14)-(Tasa Lubrificantes)-(Óleo)-(None)	1	[{"added": {}}]	22	1
2753	2026-08-14 09:10:57.98151-03	1498	1498 - (2026-08-14)-(FLSmidth)-(Misto)-(13340)	1	[{"added": {}}]	22	1
2754	2026-08-14 09:14:51.299324-03	1499	1499 - (2026-08-14)-(FLSmidth)-(Papelão)-(12980)	1	[{"added": {}}]	22	1
2755	2026-08-14 09:14:58.671957-03	1498	1498 - (2026-08-14)-(FLSmidth)-(Misto)-(360)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2756	2026-08-14 09:26:48.193579-03	1499	1499 - (2026-08-14)-(FLSmidth)-(Papelão)-(140)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2757	2026-08-14 09:42:54.433009-03	1497	1497 - (2026-08-14)-(Tasa Lubrificantes)-(Óleo)-(930)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2758	2026-08-14 09:53:15.84079-03	84	Thalyson	2	[{"changed": {"fields": ["Nome", "Abrevia\\u00e7\\u00e3o"]}}]	20	1
2759	2026-08-14 09:54:34.848877-03	83	Proluminas	1	[{"added": {}}]	19	1
2760	2026-08-14 09:54:43.979216-03	1497	1497 - (2026-08-14)-(Proluminas)-(Óleo)-(930)	2	[{"changed": {"fields": ["Cliente"]}}]	22	1
2761	2026-08-14 10:00:40.517534-03	85	Rubens	1	[{"added": {}}]	20	1
2762	2026-08-14 10:01:04.630799-03	74	DAJ6H70	1	[{"added": {}}]	26	1
2763	2026-08-14 10:01:16.119589-03	1500	1500 - (2026-08-14)-(KGR - Base Matriz)-(Composto Orgânico)-(None)	1	[{"added": {}}]	22	1
2764	2026-08-14 10:09:36.323049-03	1500	1500 - (2026-08-14)-(KGR - Base Matriz)-(Composto Orgânico)-(8900)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2765	2026-08-14 10:47:03.648532-03	1501	1501 - (2026-08-14)-(KGR - Base Matriz)-(Composto Orgânico)-(None)	1	[{"added": {}}]	22	1
2766	2026-08-14 11:08:04.085667-03	1501	1501 - (2026-08-14)-(KGR - Base Matriz)-(Composto Orgânico)-(8050)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2767	2026-08-14 11:16:06.8993-03	1502	1502 - (2026-08-14)-(KGR - Pátio 2)-(Misto)-(11650)	1	[{"added": {}}]	22	1
2768	2026-08-14 11:20:51.844143-03	1503	1503 - (2026-08-14)-(FLSmidth)-(Madeira)-(340)	1	[{"added": {}}]	22	1
2769	2026-08-14 11:22:52.802335-03	1504	1504 - (2026-08-14)-(FLSmidth)-(Plástico)-(80)	1	[{"added": {}}]	22	1
2770	2026-08-14 11:31:59.524837-03	1505	1505 - (2026-08-14)-(Aena)-(Misto)-(620)	1	[{"added": {}}]	22	1
2883	2026-08-21 09:36:53.205912-03	3	Corex - Antas Norte	2	[{"changed": {"fields": ["Nome fantasia"]}}]	19	1
2771	2026-08-14 14:53:15.284132-03	1485	1485 - (2026-08-13)-(Litucera)-(Misto)-(15800)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
2772	2026-08-14 17:41:56.147638-03	1506	1506 - (2026-08-14)-(Geosol)-(Misto de Perigosos)-(410)	1	[{"added": {}}]	22	1
2773	2026-08-17 10:37:07.71293-03	1507	1507 - (2026-08-17)-(SL8 Reciclagem)-(Plástico)-(None)	1	[{"added": {}}]	22	1
2774	2026-08-17 10:37:23.426018-03	1508	1508 - (2026-08-17)-(SL8 Reciclagem)-(Plástico)-(None)	1	[{"added": {}}]	22	1
2775	2026-08-17 10:39:16.930105-03	1509	1509 - (2026-08-17)-(Geominas)-(Misto)-(9800)	1	[{"added": {}}]	22	1
2776	2026-08-17 10:42:46.386757-03	1509	1509 - (2026-08-17)-(Geominas)-(Misto)-(370)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2777	2026-08-17 11:08:33.997456-03	1507	1507 - (2026-08-17)-(SL8 Reciclagem)-(Plástico)-(5790)	2	[{"changed": {"fields": ["Pb", "Adi\\u00e7\\u00e3o"]}}]	22	1
2778	2026-08-17 11:09:39.915193-03	1508	1508 - (2026-08-17)-(SL8 Reciclagem)-(Plástico)-(None)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2779	2026-08-17 11:47:58.610893-03	1508	1508 - (2026-08-17)-(SL8 Reciclagem)-(Plástico)-(6900)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2780	2026-08-17 11:49:01.206031-03	1508	1508 - (2026-08-17)-(SL8 Reciclagem)-(Plástico)-(6900)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
2781	2026-08-17 14:49:55.288505-03	1510	1510 - (2026-08-17)-(SL8 Reciclagem)-(Plástico)-(None)	1	[{"added": {}}]	22	1
2782	2026-08-17 14:57:10.419846-03	1511	1511 - (2026-08-17)-(Posto Cidade Jardim)-(Misto de CSAO)-(930)	1	[{"added": {}}]	22	1
2783	2026-08-17 14:57:33.868075-03	1511	1511 - (2026-08-17)-(Posto Cidade Jardim)-(Misto de CSAO)-(1018)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2784	2026-08-17 15:00:02.239394-03	1511	1511 - (2026-08-17)-(Posto Cidade Jardim)-(Misto de CSAO)-(930)	2	[{"changed": {"fields": ["Tara", "Os"]}}]	22	1
2785	2026-08-17 15:02:56.401009-03	1502	1502 - (2026-08-14)-(KGR - Pátio 2)-(Misto)-(1890)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2786	2026-08-17 15:16:38.91804-03	1510	1510 - (2026-08-17)-(SL8 Reciclagem)-(Plástico)-(3420)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2787	2026-08-17 15:16:52.953969-03	1510	1510 - (2026-08-17)-(SL8 Reciclagem)-(Plástico)-(3420)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
2788	2026-08-18 08:22:23.048419-03	1512	1512 - (2026-08-18)-(Cerâmica Carajás)-(Cavaco)-(27550)	1	[{"added": {}}]	22	1
2789	2026-08-18 08:28:26.635418-03	84	Auto Posto Altamira	1	[{"added": {}}]	19	1
2790	2026-08-18 08:28:57.341989-03	1513	1513 - (2026-08-17)-(Auto Posto Altamira)-(Misto de CSAO)-(1780)	1	[{"added": {}}]	22	1
2791	2026-08-18 10:31:03.909694-03	1514	1514 - (2026-08-18)-(Epiroc)-(Madeira)-(280)	1	[{"added": {}}]	22	1
2792	2026-08-18 10:36:33.124319-03	1515	1515 - (2026-08-18)-(Epiroc)-(Plástico)-(10180)	1	[{"added": {}}]	22	1
2793	2026-08-18 10:51:16.141838-03	1515	1515 - (2026-08-18)-(Epiroc)-(Plástico)-(130)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2794	2026-08-18 11:33:21.537938-03	1516	1516 - (2026-08-18)-(Ômega Service)-(Misto de CSAO)-(6050)	1	[{"added": {}}]	22	1
2795	2026-08-18 11:48:49.310069-03	1516	1516 - (2026-08-18)-(Ômega Service)-(Misto de CSAO)-(780)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2796	2026-08-18 14:28:09.164094-03	1517	1517 - (2026-08-18)-(Vale - Mina de Carajás)-(Plástico)-(670)	1	[{"added": {}}]	22	1
2797	2026-08-18 15:13:22.77396-03	1518	1518 - (2026-08-18)-(Vale - Mina de Carajás)-(Plástico)-(23750)	1	[{"added": {}}]	22	1
2798	2026-08-18 15:14:29.930536-03	1519	1519 - (2026-08-18)-(Votorantim)-(Cavaco)-(28740)	1	[{"added": {}}]	22	1
2799	2026-08-18 15:26:23.979163-03	1518	1518 - (2026-08-18)-(Vale - Mina de Carajás)-(Plástico)-(2580)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2800	2026-08-18 15:30:25.341333-03	1520	1520 - (2026-08-18)-(Vale - S11D)-(Big Bag)-(23100)	1	[{"added": {}}]	22	1
2801	2026-08-18 15:41:25.124658-03	1521	1521 - (2026-08-18)-(Condomínio Nova Vida)-(Misto)-(10060)	1	[{"added": {}}]	22	1
2802	2026-08-18 15:41:41.161358-03	1520	1520 - (2026-08-18)-(Vale - S11D)-(Big Bag)-(5790)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2803	2026-08-18 16:02:43.466978-03	1521	1521 - (2026-08-18)-(Condomínio Nova Vida)-(Misto)-(700)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2804	2026-08-18 17:01:27.770816-03	1522	1522 - (2026-08-18)-(OZ - Antas Norte)-(Misto)-(13180)	1	[{"added": {}}]	22	1
2805	2026-08-18 17:02:03.576311-03	1523	1523 - (2026-08-18)-(OZ - Antas Norte)-(Papelão)-(1)	1	[{"added": {}}]	22	1
2806	2026-08-18 17:10:42.930521-03	1522	1522 - (2026-08-18)-(OZ - Antas Norte)-(Misto)-(330)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2807	2026-08-18 17:12:35.957626-03	1523	1523 - (2026-08-18)-(OZ - Antas Norte)-(Papelão)-(12850)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2808	2026-08-18 17:20:54.590274-03	1523	1523 - (2026-08-18)-(OZ - Antas Norte)-(Papelão)-(140)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2809	2026-08-18 17:25:13.675348-03	1524	1524 - (2026-08-18)-(Armac)-(Misto de Perigosos)-(4930)	1	[{"added": {}}]	22	1
2810	2026-08-18 17:39:45.8928-03	1524	1524 - (2026-08-18)-(Armac)-(Misto de Perigosos)-(90)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2811	2026-08-19 10:24:41.157388-03	1525	1525 - (2026-08-19)-(Sotreq - Parauapebas)-(Madeira)-(15790)	1	[{"added": {}}]	22	1
2812	2026-08-19 10:44:19.222411-03	1525	1525 - (2026-08-19)-(Sotreq - Parauapebas)-(Madeira)-(2290)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2813	2026-08-19 10:44:36.864294-03	1525	1525 - (2026-08-19)-(Sotreq - Parauapebas)-(Madeira)-(2290)	2	[{"changed": {"fields": ["Placa"]}}]	22	1
2814	2026-08-19 10:49:42.69361-03	10	N.E.	1	[{"added": {}}]	27	1
2815	2026-08-19 14:27:54.876155-03	86	Darcio	1	[{"added": {}}]	20	1
2816	2026-08-19 14:28:18.327833-03	75	SDC8E13	1	[{"added": {}}]	26	1
2817	2026-08-19 14:29:02.660274-03	1526	1526 - (2026-08-19)-(IPC)-(Plástico)-(None)	1	[{"added": {}}]	22	1
2818	2026-08-19 14:38:29.47926-03	1526	1526 - (2026-08-19)-(IPC)-(Plástico)-(11020)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
2819	2026-08-19 14:38:48.890503-03	1526	1526 - (2026-08-19)-(IPC)-(Plástico)-(None)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
2820	2026-08-19 14:47:25.605195-03	1526	1526 - (2026-08-19)-(IPC)-(Plástico)-(None)	2	[{"changed": {"fields": ["Motorista"]}}]	22	1
2821	2026-08-19 14:48:57.517451-03	1526	1526 - (2026-08-19)-(IPC)-(None)-(None)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
2822	2026-08-19 14:49:48.924024-03	1526	1526 - (2026-08-19)-(IPC)-(None)-(None)	2	[{"changed": {"fields": ["Respons\\u00e1vel"]}}]	22	1
2823	2026-08-19 14:50:50.995212-03	1526	1526 - (2026-08-19)-(IPC)-(Plástico)-(None)	2	[{"changed": {"fields": ["Motorista", "Res\\u00edduo", "Respons\\u00e1vel"]}}]	22	1
2824	2026-08-19 15:23:47.584234-03	76	LXC5167	1	[{"added": {}}]	26	1
2825	2026-08-19 15:24:43.918902-03	1527	1527 - (2026-08-19)-(Sucatem)-(Madeira)-(11260)	1	[{"added": {}}]	22	1
2826	2026-08-19 16:12:34.356061-03	1527	1527 - (2026-08-19)-(Sucatem)-(Madeira)-(1570)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2827	2026-08-19 16:26:09.743451-03	1526	1526 - (2026-08-19)-(IPC)-(Plástico)-(None)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2828	2026-08-19 16:52:43.907573-03	1526	1526 - (2026-08-19)-(IPC)-(Plástico)-(3300)	2	[{"changed": {"fields": ["Pb", "Adi\\u00e7\\u00e3o"]}}]	22	1
2829	2026-08-19 17:02:10.208018-03	1528	1528 - (2026-08-19)-(OZ - Pedra Branca)-(None)-(6320)	1	[{"added": {}}]	22	1
2830	2026-08-19 17:35:03.286647-03	1528	1528 - (2026-08-19)-(OZ - Pedra Branca)-(Misto)-(6320)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
2831	2026-08-19 17:41:48.55925-03	1529	1529 - (2026-08-19)-(IPC)-(Plástico)-(3180)	1	[{"added": {}}]	22	1
2832	2026-08-19 17:51:10.289133-03	1530	1530 - (2026-08-19)-(IPC)-(Plástico)-(None)	1	[{"added": {}}]	22	1
2833	2026-08-19 18:10:59.849131-03	1530	1530 - (2026-08-19)-(IPC)-(Plástico)-(2330)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2834	2026-08-19 18:12:07.309986-03	1530	1530 - (2026-08-19)-(IPC)-(Plástico)-(2330)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
2835	2026-08-20 08:24:54.014674-03	1531	1531 - (2026-08-20)-(Votorantim)-(Cavaco)-(27860)	1	[{"added": {}}]	22	1
2836	2026-08-20 08:38:35.587702-03	1532	1532 - (2026-08-20)-(Prefeitura de Parauapebas)-(Composto Orgânico)-(13070)	1	[{"added": {}}]	22	1
2837	2026-08-20 08:39:00.836096-03	1501	1501 - (2026-08-14)-(Prefeitura de Parauapebas)-(Composto Orgânico)-(8050)	2	[{"changed": {"fields": ["Cliente"]}}]	22	1
2838	2026-08-20 08:39:10.869208-03	1500	1500 - (2026-08-14)-(Prefeitura de Parauapebas)-(Composto Orgânico)-(8900)	2	[{"changed": {"fields": ["Cliente"]}}]	22	1
2839	2026-08-20 08:41:31.253119-03	108	2026-08-19 - RWT4E53 - 13450 Kg	1	[{"added": {}}]	24	1
2840	2026-08-20 08:42:25.36789-03	1532	1532 - (2026-08-19)-(Prefeitura de Parauapebas)-(Composto Orgânico)-(13070)	2	[{"changed": {"fields": ["Data"]}}]	22	1
2841	2026-08-20 08:49:10.647884-03	85	Prefeitura de Curionópolis	1	[{"added": {}}]	19	1
2842	2026-08-20 08:49:17.509153-03	1532	1532 - (2026-08-19)-(Prefeitura de Curionópolis)-(Composto Orgânico)-(13070)	2	[{"changed": {"fields": ["Cliente"]}}]	22	1
2843	2026-08-20 08:49:29.898721-03	1532	1532 - (2026-08-19)-(Prefeitura de Curionópolis)-(Composto Orgânico)-(13070)	2	[{"changed": {"fields": ["Adi\\u00e7\\u00e3o"]}}]	22	1
2844	2026-08-20 08:51:19.914422-03	1218	1218 - (2026-04-07)-(Prefeitura de Curionópolis)-(Composto Orgânico)-(14450)	2	[{"changed": {"fields": ["Cliente"]}}]	22	1
2845	2026-08-20 08:51:34.386511-03	1217	1217 - (2026-04-07)-(Prefeitura de Curionópolis)-(Composto Orgânico)-(16400)	2	[{"changed": {"fields": ["Cliente"]}}]	22	1
2846	2026-08-20 09:50:59.937051-03	1533	1533 - (2026-08-20)-(Vale - Mina de Carajás)-(Plástico Maleável)-(3900)	1	[{"added": {}}]	22	1
2847	2026-08-20 10:15:53.121489-03	87	Thiago L. F. Leitao	1	[{"added": {}}]	20	1
2848	2026-08-20 10:16:43.943965-03	1534	1534 - (2026-08-20)-(Leopel)-(Plástico)-(None)	1	[{"added": {}}]	22	1
2849	2026-08-20 10:43:04.718066-03	109	2026-08-19 - JBH1I08 - 15750 Kg	1	[{"added": {}}]	24	1
2850	2026-08-20 11:27:09.501827-03	77	FCB2E53	1	[{"added": {}}]	26	1
2851	2026-08-20 11:27:15.631409-03	1534	1534 - (2026-08-20)-(Leopel)-(Plástico)-(None)	2	[{"changed": {"fields": ["Placa"]}}]	22	1
2852	2026-08-20 11:46:01.598729-03	1535	1535 - (2026-08-20)-(Canopus Veículos)-(Papelão)-(10710)	1	[{"added": {}}]	22	1
2853	2026-08-20 11:47:01.428523-03	1536	1536 - (2026-08-20)-(Canopus Veículos)-(Misto)-(1)	1	[{"added": {}}]	22	1
2854	2026-08-20 11:51:31.346979-03	1535	1535 - (2026-08-20)-(Canopus Veículos)-(Papelão)-(90)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2855	2026-08-20 11:56:36.817861-03	1536	1536 - (2026-08-20)-(Canopus Veículos)-(Misto)-(10620)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2856	2026-08-20 14:24:02.154707-03	1536	1536 - (2026-08-20)-(Canopus Veículos)-(Misto)-(540)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2857	2026-08-20 14:25:59.128392-03	1536	1536 - (2026-08-20)-(Foraco)-(Misto)-(540)	2	[{"changed": {"fields": ["Cliente"]}}]	22	1
2858	2026-08-20 14:46:50.104651-03	1537	1537 - (2026-08-20)-(Geominas)-(Plástico)-(13350)	1	[{"added": {}}]	22	1
2859	2026-08-20 14:48:13.830515-03	1538	1538 - (2026-08-20)-(Geominas)-(Madeira)-(1)	1	[{"added": {}}]	22	1
2860	2026-08-20 14:54:23.720415-03	1539	1539 - (2026-08-20)-(OZ - Antas Norte)-(Misto de Perigosos)-(490)	1	[{"added": {}}]	22	1
2861	2026-08-20 15:00:23.372326-03	1537	1537 - (2026-08-20)-(Geominas)-(Plástico)-(90)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2862	2026-08-20 15:04:32.983686-03	1534	1534 - (2026-08-20)-(Leopel)-(Plástico)-(20070)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2863	2026-08-20 15:11:43.471568-03	1538	1538 - (2026-08-20)-(Geominas)-(Madeira)-(13260)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2864	2026-08-20 15:23:11.812974-03	1534	1534 - (2026-08-20)-(Leopel)-(Papelão)-(20070)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
2865	2026-08-20 15:26:35.352731-03	1538	1538 - (2026-08-20)-(Geominas)-(Madeira)-(450)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2866	2026-08-20 15:33:21.849583-03	1537	1537 - (2026-08-20)-(Geominas)-(Misto)-(90)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
2867	2026-08-20 16:16:57.238666-03	1540	1540 - (2026-08-20)-(VIX Ambiental)-(Misto de Perigosos)-(None)	1	[{"added": {}}]	22	1
2868	2026-08-20 16:27:42.061253-03	1541	1541 - (2026-08-20)-(Reuse)-(Plástico)-(4720)	1	[{"added": {}}]	22	1
2869	2026-08-20 16:30:31.317721-03	1542	1542 - (2026-08-20)-(Auto Posto Vale Verde Filial)-(Misto de Perigosos)-(7320)	1	[{"added": {}}]	22	1
2870	2026-08-20 16:32:58.774504-03	1543	1543 - (2026-08-20)-(PA PME Gabinete do Comando Geral)-(Misto)-(9540)	1	[{"added": {}}]	22	1
2871	2026-08-20 16:37:43.492056-03	1544	1544 - (2026-08-20)-(KGR - Base Matriz)-(Orgânico)-(17510)	1	[{"added": {}}]	22	1
2872	2026-08-20 16:38:02.2485-03	1544	1544 - (2026-08-20)-(KGR - Base Matriz)-(Composto Orgânico)-(17510)	2	[{"changed": {"fields": ["Res\\u00edduo"]}}]	22	1
2873	2026-08-20 16:48:16.035376-03	1543	1543 - (2026-08-20)-(PA PME Gabinete do Comando Geral)-(Misto)-(190)	2	[{"changed": {"fields": ["Tara", "Respons\\u00e1vel", "Os", "Entrada"]}}]	22	1
2874	2026-08-20 17:13:10.783861-03	1542	1542 - (2026-08-20)-(Auto Posto Vale Verde Filial)-(Misto de Perigosos)-(1380)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2875	2026-08-20 17:29:16.829968-03	1540	1540 - (2026-08-20)-(VIX Ambiental)-(Misto de Perigosos)-(13730)	2	[{"changed": {"fields": ["Pb"]}}]	22	1
2876	2026-08-21 08:05:59.076048-03	1545	1545 - (2026-08-21)-(Vale - Mina de Carajás)-(Papelão)-(0)	1	[{"added": {}}]	22	1
2877	2026-08-21 08:24:29.999513-03	1545	1545 - (2026-08-21)-(Vale - Mina de Carajás)-(Papelão)-(1240)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
2878	2026-08-21 08:41:25.082807-03	1546	1546 - (2026-08-21)-(Vale - Mina de Carajás)-(Plástico Rígido)-(24710)	1	[{"added": {}}]	22	1
2879	2026-08-21 08:47:20.601998-03	1547	1547 - (2026-08-21)-(Vale - Mina de Carajás)-(Big Bag)-(19590)	1	[{"added": {}}]	22	1
2880	2026-08-21 08:50:59.496709-03	1548	1548 - (2026-08-21)-(Vale - Mina de Carajás)-(Plástico Rígido)-(0)	1	[{"added": {}}]	22	1
2881	2026-08-21 08:59:12.203988-03	1547	1547 - (2026-08-21)-(Vale - Mina de Carajás)-(Big Bag)-(2350)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2882	2026-08-21 09:36:43.321444-03	4	Corex - Pedra Branca	2	[{"changed": {"fields": ["Nome fantasia"]}}]	19	1
2884	2026-08-21 10:30:15.398671-03	1546	1546 - (2026-08-21)-(Vale - Mina de Carajás)-(Plástico Rígido)-(3500)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2885	2026-08-21 10:32:04.51951-03	1548	1548 - (2026-08-21)-(Vale - Mina de Carajás)-(Plástico Rígido)-(2320)	2	[{"changed": {"fields": ["Pb", "Tara"]}}]	22	1
2886	2026-08-21 11:08:39.073406-03	1549	1549 - (2026-08-21)-(Esco)-(RCC)-(12010)	1	[{"added": {}}]	22	1
2887	2026-08-21 11:10:26.384899-03	1549	1549 - (2026-08-21)-(Esco)-(RCC)-(2660)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2888	2026-08-21 14:17:57.560784-03	1550	1550 - (2026-08-21)-(Geosol)-(Misto de Perigosos)-(400)	1	[{"added": {}}]	22	1
2889	2026-08-21 14:19:39.663785-03	1551	1551 - (2026-08-21)-(Geosol)-(Misto de Perigosos)-(270)	1	[{"added": {}}]	22	1
2890	2026-08-21 14:19:56.171591-03	1551	1551 - (2026-08-21)-(Geosol)-(Misto de Perigosos)-(270)	2	[{"changed": {"fields": ["Os"]}}]	22	1
2891	2026-08-21 14:23:22.994995-03	1552	1552 - (2026-08-21)-(Civil Master)-(Misto)-(10690)	1	[{"added": {}}]	22	1
2892	2026-08-21 16:43:41.032742-03	1552	1552 - (2026-08-21)-(Civil Master)-(Misto)-(620)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2893	2026-08-21 17:20:26.864996-03	1553	1553 - (2026-08-21)-(Sotreq - Parauapebas)-(Madeira)-(15540)	1	[{"added": {}}]	22	1
2894	2026-08-21 17:33:05.299966-03	1553	1553 - (2026-08-21)-(Sotreq - Parauapebas)-(Madeira)-(2220)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
2895	2026-08-24 08:04:37.328466-03	1554	1554 - (2026-08-24)-(Votorantim)-(Cavaco)-(31190)	1	[{"added": {}}]	22	1
2896	2026-08-24 08:34:28.110587-03	1555	1555 - (2026-08-24)-(Vale - Mina de Carajás)-(Papelão)-(3160)	1	[{"added": {}}]	22	1
2897	2026-08-24 10:09:43.39484-03	110	2026-08-24 - NSZ4472 - 9410 Kg	1	[{"added": {}}]	24	1
2898	2026-08-24 10:11:38.910716-03	1556	1556 - (2026-08-24)-(Foraco)-(Misto)-(450)	1	[{"added": {}}]	22	1
2899	2026-08-24 11:51:51.672351-03	1557	1557 - (2026-08-24)-(Foraco)-(Misto de Perigosos)-(1090)	1	[{"added": {}}]	22	1
2900	2026-08-24 16:11:09.325539-03	1558	1558 - (2026-08-24)-(Foraco)-(Borracha Industrial)-(6370)	1	[{"added": {}}]	22	1
2901	2026-08-24 17:10:22.846931-03	1559	1559 - (2026-08-24)-(Foraco)-(Madeira)-(550)	1	[{"added": {}}]	22	1
2902	2026-08-24 17:10:41.66299-03	1558	1558 - (2026-08-24)-(Foraco)-(Borracha Industrial)-(510)	2	[{"changed": {"fields": ["Tara"]}}]	22	1
\.


--
-- Data for Name: django_content_type; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.django_content_type (id, app_label, model) FROM stdin;
1	admin	logentry
2	auth	permission
3	auth	group
4	auth	user
5	contenttypes	contenttype
6	sessions	session
7	catalog	authgroup
8	catalog	authgrouppermissions
9	catalog	authpermission
10	catalog	authuser
11	catalog	authusergroups
12	catalog	authuseruserpermissions
13	catalog	cargas
14	catalog	classesresduos
15	catalog	djangoadminlog
16	catalog	djangocontenttype
17	catalog	djangomigrations
18	catalog	djangosession
19	catalog	empresas
20	catalog	motoristas
21	catalog	movimentaes
22	catalog	pesagens
23	catalog	resduos
24	catalog	taras
25	catalog	tiposequipamentos
26	catalog	veculos
27	catalog	tiposveculos
28	catalog	classeresiduo
29	catalog	motorista
30	catalog	tara
31	catalog	pesagem
32	catalog	movimentacao
33	catalog	empresa
34	catalog	carga
35	catalog	residuo
36	catalog	classeresiduos
\.


--
-- Data for Name: django_migrations; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.django_migrations (id, app, name, applied) FROM stdin;
1	contenttypes	0001_initial	2025-07-02 16:52:26.99798-03
2	auth	0001_initial	2025-07-02 16:52:27.062048-03
3	admin	0001_initial	2025-07-02 16:52:27.07876-03
4	admin	0002_logentry_remove_auto_add	2025-07-02 16:52:27.084331-03
5	admin	0003_logentry_add_action_flag_choices	2025-07-02 16:52:27.089676-03
6	contenttypes	0002_remove_content_type_name	2025-07-02 16:52:27.115447-03
7	auth	0002_alter_permission_name_max_length	2025-07-02 16:52:27.122344-03
8	auth	0003_alter_user_email_max_length	2025-07-02 16:52:27.12906-03
9	auth	0004_alter_user_username_opts	2025-07-02 16:52:27.133488-03
10	auth	0005_alter_user_last_login_null	2025-07-02 16:52:27.139064-03
11	auth	0006_require_contenttypes_0002	2025-07-02 16:52:27.140116-03
12	auth	0007_alter_validators_add_error_messages	2025-07-02 16:52:27.145682-03
13	auth	0008_alter_user_username_max_length	2025-07-02 16:52:27.158546-03
14	auth	0009_alter_user_last_name_max_length	2025-07-02 16:52:27.166247-03
15	auth	0010_alter_group_name_max_length	2025-07-02 16:52:27.171699-03
16	auth	0011_update_proxy_permissions	2025-07-02 16:52:27.178208-03
17	auth	0012_alter_user_first_name_max_length	2025-07-02 16:52:27.183636-03
18	sessions	0001_initial	2025-07-02 16:52:27.190972-03
19	catalog	0001_initial	2025-07-03 14:11:46.398045-03
20	catalog	0002_alter_teste_options	2025-07-03 14:11:46.402463-03
21	catalog	0003_alter_teste_options	2025-07-03 14:11:46.418203-03
22	catalog	0004_testes_delete_teste	2025-07-03 14:11:46.423541-03
23	catalog	0005_authgroup_authgrouppermissions_authpermission_and_more	2025-07-03 14:11:46.436831-03
24	catalog	0006_delete_testes	2025-07-03 14:11:46.438901-03
25	catalog	0007_tiposveculos	2025-07-03 17:11:38.295701-03
26	catalog	0008_delete_authgroup_delete_authgrouppermissions_and_more	2025-07-04 17:19:56.737249-03
27	catalog	0009_alter_resduos_options	2025-07-08 16:18:24.318636-03
\.


--
-- Data for Name: django_session; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.django_session (session_key, session_data, expire_date) FROM stdin;
wlvu3tvudphcj1njmp5a8mok92x9vbal	.eJxVjMEOwiAQRP-FsyHs2m7Bo3e_gSwslaqhSWlPxn-3JD3obTLvzbyV523Nfqtp8ZOoiwJ1-u0Cx2cqDciDy33WcS7rMgXdFH3Qqm-zpNf1cP8OMte8r2NyBglC5yyH0bDFloXi0EUGGSkYwjNg76iHJAYsuMEGQmNRdqw-X9eXNzw:1uXNe2:PaoqQh5UALN1runuVhjwoH-U1v-axXoCDK8LbXUJfhc	2025-07-17 14:22:46.073628-03
93o8oxmm7g90rtwmwa8ycr4pzoiezrsx	.eJxVjMEOwiAQRP-FsyHs2m7Bo3e_gSwslaqhSWlPxn-3JD3obTLvzbyV523Nfqtp8ZOoiwJ1-u0Cx2cqDciDy33WcS7rMgXdFH3Qqm-zpNf1cP8OMte8r2NyBglC5yyH0bDFloXi0EUGGSkYwjNg76iHJAYsuMEGQmNRdqw-X9eXNzw:1uZrRF:lVr7v_dgKZjpCUG8zKw-dAZIwDS7NVnSPtRNcqe0lG8	2025-07-24 10:35:49.93585-03
ayx433hl11qmguwhay3dv7xiwrzllf4s	.eJxVjMEOwiAQRP-FsyHs2m7Bo3e_gSwslaqhSWlPxn-3JD3obTLvzbyV523Nfqtp8ZOoiwJ1-u0Cx2cqDciDy33WcS7rMgXdFH3Qqm-zpNf1cP8OMte8r2NyBglC5yyH0bDFloXi0EUGGSkYwjNg76iHJAYsuMEGQmNRdqw-X9eXNzw:1ugOTm:Hwwci1PuiIL5U2MuShD_g5Vh3yYPglw0oTFisyzJtcM	2025-08-11 11:05:26.345169-03
9kqae50j3jdxiwwiez0on58x2mprq89o	.eJxVjMEOwiAQRP-FsyHs2m7Bo3e_gSwslaqhSWlPxn-3JD3obTLvzbyV523Nfqtp8ZOoiwJ1-u0Cx2cqDciDy33WcS7rMgXdFH3Qqm-zpNf1cP8OMte8r2NyBglC5yyH0bDFloXi0EUGGSkYwjNg76iHJAYsuMEGQmNRdqw-X9eXNzw:1ulTag:dpJOMs9EDJ8n9JFDaayBpxb2xkVj1nXyJS8BLD_1oTw	2025-08-25 11:33:34.541927-03
6wnyr4j1tkl0ys01j2plkr0fkjw2l2wx	.eJxVjMEOwiAQRP-FsyHs2m7Bo3e_gSwslaqhSWlPxn-3JD3obTLvzbyV523Nfqtp8ZOoiwJ1-u0Cx2cqDciDy33WcS7rMgXdFH3Qqm-zpNf1cP8OMte8r2NyBglC5yyH0bDFloXi0EUGGSkYwjNg76iHJAYsuMEGQmNRdqw-X9eXNzw:1uqYML:_zMnUznfvbGt9V7CjZfR0Y62Rv73dqq3vPfcvNdLpEM	2025-09-08 11:39:45.532268-03
hjfb21vmb0y5nfrcuk1ju4i2gw76so57	.eJxVjMEOwiAQRP-FsyHs2m7Bo3e_gSwslaqhSWlPxn-3JD3obTLvzbyV523Nfqtp8ZOoiwJ1-u0Cx2cqDciDy33WcS7rMgXdFH3Qqm-zpNf1cP8OMte8r2NyBglC5yyH0bDFloXi0EUGGSkYwjNg76iHJAYsuMEGQmNRdqw-X9eXNzw:1uvwJY:02QNCDqiXauEotqf3fpaTdV0UTI2dutvbTpFeiWK-6U	2025-09-23 08:15:08.322105-03
4qb79mvvfxjunv2k0udxijs2fbn5cqzh	.eJxVjMEOwiAQRP-FsyHs2m7Bo3e_gSwslaqhSWlPxn-3JD3obTLvzbyV523Nfqtp8ZOoiwJ1-u0Cx2cqDciDy33WcS7rMgXdFH3Qqm-zpNf1cP8OMte8r2NyBglC5yyH0bDFloXi0EUGGSkYwjNg76iHJAYsuMEGQmNRdqw-X9eXNzw:1v1Op9:4bPHOmH7ixNzpZ2qt8hNMcoszmfHMwnO493VP7Q1D98	2025-10-08 09:42:19.332826-03
m0d77wkerw5wzq23ugaupkmawi23ls3e	.eJxVjMsOgjAQAP9lz6bp9oGUo3e-odltF0FNm1A4Gf_dkHDQ68xk3hBp3-a4N1njkmEAhMsvY0pPKYfIDyr3qlIt27qwOhJ12qbGmuV1O9u_wUxthgFEui4J8cTokYldcNpgFmOCoYmFyE5OG2t6T9jb5D15jR2Gax-cTQE-XwOCN7s:1v9jAR:A9SkJcUs914XbmXmVivESvyQDcqeR-92L4OmwYDcHCg	2025-10-31 09:02:43.157416-03
akt2v6avg5i18slj88xyaqf3kz2mgz49	.eJxVjMsOgjAQAP9lz6bp9oGUo3e-odltF0FNm1A4Gf_dkHDQ68xk3hBp3-a4N1njkmEAhMsvY0pPKYfIDyr3qlIt27qwOhJ12qbGmuV1O9u_wUxthgFEui4J8cTokYldcNpgFmOCoYmFyE5OG2t6T9jb5D15jR2Gax-cTQE-XwOCN7s:1v9jEW:IzQ3oETnEnx1qPOPRSV30sG9wkUdZ4_IOjevcmV3yRQ	2025-10-31 09:06:56.61703-03
0duxcqqtky1qhowdcjjmcb2uugt9xzdw	.eJxVjMsOgjAQAP9lz6bp9oGUo3e-odltF0FNm1A4Gf_dkHDQ68xk3hBp3-a4N1njkmEAhMsvY0pPKYfIDyr3qlIt27qwOhJ12qbGmuV1O9u_wUxthgFEui4J8cTokYldcNpgFmOCoYmFyE5OG2t6T9jb5D15jR2Gax-cTQE-XwOCN7s:1vEoLL:msSPZLxiot2Dakn0rpq6cMMw5RQEgUniC0a6r9PbfFU	2025-11-14 09:34:59.918795-03
c017pvdlen5rb43uhgrovcjpd652qe7w	.eJxVjMsOgjAQAP9lz6bp9oGUo3e-odltF0FNm1A4Gf_dkHDQ68xk3hBp3-a4N1njkmEAhMsvY0pPKYfIDyr3qlIt27qwOhJ12qbGmuV1O9u_wUxthgFEui4J8cTokYldcNpgFmOCoYmFyE5OG2t6T9jb5D15jR2Gax-cTQE-XwOCN7s:1vJtwD:YzkEqp44sG1pH-780Bt8gHhPQf7y_EPAjILw1sY0IEI	2025-11-28 10:34:05.163264-03
0mdwqhjibx2ji72efn4l7ar0imzrw93o	.eJxVjMsOgjAQAP9lz6bp9oGUo3e-odltF0FNm1A4Gf_dkHDQ68xk3hBp3-a4N1njkmEAhMsvY0pPKYfIDyr3qlIt27qwOhJ12qbGmuV1O9u_wUxthgFEui4J8cTokYldcNpgFmOCoYmFyE5OG2t6T9jb5D15jR2Gax-cTQE-XwOCN7s:1vP2Sy:yyUNxnFPR_WBkg-Tl3sf_-9eyL8xrZaglPX_OMrUNpM	2025-12-12 14:41:08.270034-03
v8q4wxhinsy53dvlsjsjv688x3yd80vg	.eJxVjMsOgjAQAP9lz6bp9oGUo3e-odltF0FNm1A4Gf_dkHDQ68xk3hBp3-a4N1njkmEAhMsvY0pPKYfIDyr3qlIt27qwOhJ12qbGmuV1O9u_wUxthgFEui4J8cTokYldcNpgFmOCoYmFyE5OG2t6T9jb5D15jR2Gax-cTQE-XwOCN7s:1vU7NX:1LlEtqcQkH_7sxrzBjSmrv7QtetPEaOV167Ab8mzqqk	2025-12-26 14:56:31.483944-03
29158nymx8ny5t4kakncbkrcitkxx4y4	.eJxVjMsOgjAQAP9lz6bp9oGUo3e-odltF0FNm1A4Gf_dkHDQ68xk3hBp3-a4N1njkmEAhMsvY0pPKYfIDyr3qlIt27qwOhJ12qbGmuV1O9u_wUxthgFEui4J8cTokYldcNpgFmOCoYmFyE5OG2t6T9jb5D15jR2Gax-cTQE-XwOCN7s:1vaGjw:8n0aXhGr74dd3mgo9wVtVXynZArPa3HcWTd0OSz7NJ0	2026-01-12 14:09:04.548938-03
udpem9wkmvd1xg2xkbbfk9bducl14blx	.eJxVjMsOgjAQAP9lz6bp9oGUo3e-odltF0FNm1A4Gf_dkHDQ68xk3hBp3-a4N1njkmEAhMsvY0pPKYfIDyr3qlIt27qwOhJ12qbGmuV1O9u_wUxthgFEui4J8cTokYldcNpgFmOCoYmFyE5OG2t6T9jb5D15jR2Gax-cTQE-XwOCN7s:1vfLPr:f1bSlV01hhuz1N3wOPv3T4btRHF7a-mXP7H2rfmKKyQ	2026-01-26 14:09:19.04506-03
7bgdbovr0wit1rduetqwyuq9xwdpzs2y	.eJxVjMsOgjAQAP9lz6bp9oGUo3e-odltF0FNm1A4Gf_dkHDQ68xk3hBp3-a4N1njkmEAhMsvY0pPKYfIDyr3qlIt27qwOhJ12qbGmuV1O9u_wUxthgFEui4J8cTokYldcNpgFmOCoYmFyE5OG2t6T9jb5D15jR2Gax-cTQE-XwOCN7s:1vkRi8:gPvkK5Heq-9BNsZGF1xiK7ajK3KDS3TQi4t6VFSyqT4	2026-02-09 15:53:16.066768-03
80t701xszsfkybpgx5fl3njv17oma8ax	.eJxVjMsOgjAQAP9lz6bp9oGUo3e-odltF0FNm1A4Gf_dkHDQ68xk3hBp3-a4N1njkmEAhMsvY0pPKYfIDyr3qlIt27qwOhJ12qbGmuV1O9u_wUxthgFEui4J8cTokYldcNpgFmOCoYmFyE5OG2t6T9jb5D15jR2Gax-cTQE-XwOCN7s:1vpWgf:64Z0fTtCFoUtAhc8IrQ95SvEciSZ0pcZVmo5ENwudEo	2026-02-23 16:12:45.085365-03
xz3m4eq3d77wfq86fx5dqfotpdb16cuy	.eJxVjMsOgjAQAP9lz6bp9oGUo3e-odltF0FNm1A4Gf_dkHDQ68xk3hBp3-a4N1njkmEAhMsvY0pPKYfIDyr3qlIt27qwOhJ12qbGmuV1O9u_wUxthgFEui4J8cTokYldcNpgFmOCoYmFyE5OG2t6T9jb5D15jR2Gax-cTQE-XwOCN7s:1vubd2:eDrZ4vzfeEXlXII0W3wl3GnJmjy1jKRqF0MwDTSFmmM	2026-03-09 16:30:00.026379-03
uizmruzx272ofna0flx2a7enwy88pt0q	.eJxVjMsOgjAQAP9lz6bp9oGUo3e-odltF0FNm1A4Gf_dkHDQ68xk3hBp3-a4N1njkmEAhMsvY0pPKYfIDyr3qlIt27qwOhJ12qbGmuV1O9u_wUxthgFEui4J8cTokYldcNpgFmOCoYmFyE5OG2t6T9jb5D15jR2Gax-cTQE-XwOCN7s:1vzgwG:q8n9sgxtlMlYp0VeykuIMH4y-Qfj0x8lta7fppSTuSU	2026-03-23 17:10:52.508799-03
kh0uizp46u5b26hjb0oy7fdm8rkduzg7	.eJxVjMsOgjAQAP9lz6bp9oGUo3e-odltF0FNm1A4Gf_dkHDQ68xk3hBp3-a4N1njkmEAhMsvY0pPKYfIDyr3qlIt27qwOhJ12qbGmuV1O9u_wUxthgFEui4J8cTokYldcNpgFmOCoYmFyE5OG2t6T9jb5D15jR2Gax-cTQE-XwOCN7s:1w4lzU:HIRe3SuO_-wJFJaWUC2gKbqx4YCWj6uiRMhFrP37k7M	2026-04-06 17:35:12.86174-03
6pw0elkwj9yvwc3ex9yvt6bunzxmxbg6	.eJxVjMsOgjAQAP9lz6bp9oGUo3e-odltF0FNm1A4Gf_dkHDQ68xk3hBp3-a4N1njkmEAhMsvY0pPKYfIDyr3qlIt27qwOhJ12qbGmuV1O9u_wUxthgFEui4J8cTokYldcNpgFmOCoYmFyE5OG2t6T9jb5D15jR2Gax-cTQE-XwOCN7s:1wA6JV:2UGmSLrCM8byIEx1VqPhlJ_zngNaPrdfRsXaXrG_n-s	2026-04-21 10:17:53.804035-03
gxzt0ls3g3804fifc635wkflyxmsqatk	.eJxVjMsOgjAQAP9lz6bp9oGUo3e-odltF0FNm1A4Gf_dkHDQ68xk3hBp3-a4N1njkmEAhMsvY0pPKYfIDyr3qlIt27qwOhJ12qbGmuV1O9u_wUxthgFEui4J8cTokYldcNpgFmOCoYmFyE5OG2t6T9jb5D15jR2Gax-cTQE-XwOCN7s:1wFVSA:57_Q61JuB_0ip1aBCv-mdu0sv5KTC17k5A20iK2zsN8	2026-05-06 08:09:10.077443-03
udiyho3q0iro9qn54h68tz96m5xirtk7	.eJxVjMsOgjAQAP9lz6bp9oGUo3e-odltF0FNm1A4Gf_dkHDQ68xk3hBp3-a4N1njkmEAhMsvY0pPKYfIDyr3qlIt27qwOhJ12qbGmuV1O9u_wUxthgFEui4J8cTokYldcNpgFmOCoYmFyE5OG2t6T9jb5D15jR2Gax-cTQE-XwOCN7s:1wkLPj:lUZKrZhyaq7VLCo-QG-iMs8OEV12hob57GeyqCW9DtI	2026-07-30 09:42:07.03313-03
sc4jmbfso9x4rdab9q1jub1iw49nb2it	.eJxVjMsOgjAQAP9lz6bp9oGUo3e-odltF0FNm1A4Gf_dkHDQ68xk3hBp3-a4N1njkmEAhMsvY0pPKYfIDyr3qlIt27qwOhJ12qbGmuV1O9u_wUxthgFEui4J8cTokYldcNpgFmOCoYmFyE5OG2t6T9jb5D15jR2Gax-cTQE-XwOCN7s:1wkoR1:fjBXuh00B_ugoZqtmsXDh53dRuJ_pc7rOAsoyy5bmAI	2026-07-31 16:41:23.607876-03
3diyz1xcx76m8eavavdjwzrr1pzstt5l	.eJxVjMsOgjAQAP9lz6bp9oGUo3e-odltF0FNm1A4Gf_dkHDQ68xk3hBp3-a4N1njkmEAhMsvY0pPKYfIDyr3qlIt27qwOhJ12qbGmuV1O9u_wUxthgFEui4J8cTokYldcNpgFmOCoYmFyE5OG2t6T9jb5D15jR2Gax-cTQE-XwOCN7s:1wmtXQ:Gw3TGQXRlmQUT3kxMlhkOt6JkP0YPfwL3IX7UrEnjN0	2026-08-06 10:32:36.854907-03
lzl4puf57szmfbfs9fsjkjjsoiwb1vop	.eJxVjMsOgjAQAP9lz6bp9oGUo3e-odltF0FNm1A4Gf_dkHDQ68xk3hBp3-a4N1njkmEAhMsvY0pPKYfIDyr3qlIt27qwOhJ12qbGmuV1O9u_wUxthgFEui4J8cTokYldcNpgFmOCoYmFyE5OG2t6T9jb5D15jR2Gax-cTQE-XwOCN7s:1wpQDN:5HetLj2XtRUQ_08UidHM8xXVf75Nw4npegukqgl-X9g	2026-08-13 09:50:21.654869-03
ydv3bj4zolvoln0cxkrvt13ah5oklpyh	.eJxVjMsOgjAQAP9lz6bp9oGUo3e-odltF0FNm1A4Gf_dkHDQ68xk3hBp3-a4N1njkmEAhMsvY0pPKYfIDyr3qlIt27qwOhJ12qbGmuV1O9u_wUxthgFEui4J8cTokYldcNpgFmOCoYmFyE5OG2t6T9jb5D15jR2Gax-cTQE-XwOCN7s:1wuUxc:eLcl-YbOQ0S1SnUl17jQxZ155KWgY2qaQy3eUhvIn7k	2026-08-27 09:55:04.729371-03
mnqutks4kz27w6ti9xr7k2zmqzfpds0i	.eJxVjMsOgjAQAP9lz6bp9oGUo3e-odltF0FNm1A4Gf_dkHDQ68xk3hBp3-a4N1njkmEAhMsvY0pPKYfIDyr3qlIt27qwOhJ12qbGmuV1O9u_wUxthgFEui4J8cTokYldcNpgFmOCoYmFyE5OG2t6T9jb5D15jR2Gax-cTQE-XwOCN7s:1wyVzB:RxCEcam486OO8LmFGW648JbC3Lb11KKryCn4tdEtuoA	2026-09-07 11:49:17.092872-03
\.


--
-- Data for Name: empresas; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.empresas (id, cnpj, "razão_social", nome_fantasia) FROM stdin;
1	13376093000103	KGR Gestão de Resíduos LTDA	KGR - Base Matriz
2	13376093000286	KGR Gestão de Resíduos LTDA	KGR - Pátio 2
5	34151100000645	Sotreq S/A	Sotreq - Parauapebas
6	34151100006414	Sotreq S/A	Sotreq - Canaã
7	00173802000608	C.A.W. Projetos e Consultoria Industrial LTDA	C.A.W.
8	43711951000858	FLSmidth Industrial Solutions	FLSmidth
9	03887613000180	Geominas Geologia e Construtora LTDA	Geominas
10	83646547001834	Geosol Geologia e Sondagens S/A	Geosol
11	47376320000104	Y & G Recicláveis LTDA	IPC
12	02617158000645	Civil Master Projetos e Construções LTDA	Civil Master
13	07115880000190	Energisa Soluções S/A	Energisa
16	23294637000214	VIX Serviços Ambientais e Engenharia LTDA	VIX Ambiental
17	42565697003294	Intertek do Brasil Inspeções LTDA	Intertek
18	28726412000122	Tasa Lubrificantes LTDA	Tasa Lubrificantes
19	82502196000187	CRKT Brasil Serviços LTDA	CKTR
20	05642273000587	Plangecon Manutenção e Serviços LTDA	Plangecon
21	07083656001217	Sandvik Mining and Rock Technology do Brasil LTDA	Sandvik
22	21042647000156	Condominio Pro Indiviso do Partage Shopping Parauapebas	Partage Shopping
23	48725405000709	Bloco dos Onze Aeroportos do Brasil SA	Aena
24	07522191001172	Rip Serviços Industriais LTDA	Rip - Escritório
15	24880008000158	Leopel Reciclagem LTDA	Leopel
14	07522191001172	Rip Serviços Industriais LTDA	Rip - Galpão
25	62011788001403	Litucera Limpeza e Engenharia LTDA	Litucera
26	04772464000410	Tecnoloc Locações de Maquinas e Equipamentos S/A	Tecnoloc
27	68067446001068	Frigol S.A.	Frigol
28	28763819000200	Epiroc Brasil Comercialização de Produtos e Serviços para Mineração e Construção LTDA	Epiroc
29	37152233000110	Comercio de Combustível Alex LTDA	Posto Alex
30	34597906000157	Traterra Construções LTDA	Traterra
31	12286891000173	Esco Supply Carajas Industria de Peças e Equipamentos LTDA	Esco
32	00242184000791	Armac Locação, Logística e Serviços S.A.	Armac
33	55837575000155	Giya Soluções em Energia LTDA	Giya
34	33931478000275	Salobo Metais S/A	Vale - Salobo
35	12402255000240	Atlântico - Concessionária de Transmissão de Energia do Brasil S.A.	State Grid
36	02971360001057	DIsveco LTDA	Canopus Veículos
37	07134777000198	Ômega Service e Montagens Industriais LTDA	Ômega Service
38	19333277153	Lucia Lopes das Neves	Condomínio Nova Vida
39	23511065000105	J. P. Manutenção de Equipamentos LTDA	Hidral Press
40	33469777000159	Auto Posto Boa Ventura LTDA	Posto Boa Ventura
41	34619494000290	Auto Posto Vale Verde LTDA	Auto Posto Vale Verde Filial
42	20282565000116	ISL Comércio de Combustíveis LTDA	ISL Centro Canaã
43	05054994000142	Polícia Militar do Estado do Pará	PA PME Gabinete do Comando Geral
45	28409261000189	AC Hiroes LTDA	Link's Manutenções de Equipamentos
44	59506213000132	Consórcio Construtor Bloco Norte	CCBN
46	45057052000132	Auto Posto Buritis LTDA	VS-10
47	28800564000128	Associação de Pais e Amigos dos Autistas de Paraupebas	Apaut
49	50937564000638	Correias Mercúrio SA Industria e Comércio	Correias Mercúrio
48	02916265014110	JBS SA	Friboi Frigorifico JBS
50	51682001000102	Cerâmica Carajás Indústria e Comércio LTDA	Cerâmica Carajás
51	20502605000279	Recapagem Alterosa LTDA	Alterosa Pneus
52	01457491000167	Reciclel Industria de Artefatos de Borrachas LTDA	Reciclel Borrachas
53	08100057001065	Tecnogera Locação e Transformação de Energia SA	Tecnogera
54	33592510037074	Vale	Vale - Mina de Carajás
55	33592510008996	Vale	Vale - S11D
56	12058518002290	Mia Comércio de Calçados LTDA	Sapatinho de Luxo
57	51228018000186	Truck Service Comercio de Auto Pecas e Serviços LTDA	Truck Service
58	41266456000185	ISL Rio Verde Comércio de Combustíveis LTDA	ISL Rio Verde
59	33592510045174	Vale S/A	Vale - Serra Leste
60	04493999000290	Virtu GNL S.A.	Virtu GNL - Parauapebas
61	22980999000115	Prefeitura Municipal de Parauapebas	Prefeitura de Parauapebas
62	75098913000272	Taipy Construções Ltda	Taipy Construções
63	40160524000164	V. O. da Costa Dedetizadora e Serviços LTDA	VForte
64	01683516000140	Major Drilling do Brasil LTDA	Major Drilling
65	37037454000147	Cindertech Gestão de Resíduo Perigosos Eireli	Cindertech
66	34921444000181	Reuse Gestao em Sucatas Eireli	Reuse
67	07522191001172	Rip Serviços Industriais LTDA	Rip
68	09001545000278	Translocmm Terraplanagem e Serviços LTDA	Transloc
69	23963565000170	Harpia Manutenção de Equipamentos LTDA	Harpia
70	00000000000000	AC Parceria e Terraplanagem Ltda.	AC Parceria e Terraplanagem
71	00000000000	Dionata Cristiano Guarda	Dionata Cristiano Guarda
72	13792674000118	Auto Posto Cidade Jardim LTDA	Posto Cidade Jardim
73	00000000000	Agropecuária Oliveira	Agropecuária Oliveira
74	00793483000129	Hita Comercio e Serviços SA	Hita
75	33931478001328	Salobo Metais S/A	Vale - Mina Igarapé Bahia
76	10656452006897	Votorantim Cimentos	Votorantim
77	03380255000115	D I Neves Comercio e Servicos LTDA	Reci Borrachas
78	00000000000	Sucatem	Sucatem
79	33592510037821	Vale	Vale - Açaílândia
80	11468344000227	PCP Barbosa Construção Civil e Montagem Eletromecânica LTDA	PCP Barbosa
81	06069123000165	Foraco Brasil S.A.	Foraco
82	59306574000135	SL8 Reciclagem LTDA	SL8 Reciclagem
83	23821176000100	Proluminas Lubrificantes S.A.	Proluminas
84	08084043000104	Auto Posto Altamira LTDA	Auto Posto Altamira
3	07605563000586	AVB Mineração LTDA	Corex - Antas Norte
85	22938732000160	Município de Curionópolis	Prefeitura de Curionópolis
4	07605563000748	AVB Mineração LTDA	Corex - Pedra Branca
\.


--
-- Data for Name: motoristas; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.motoristas (id, nome, "abreviação", empresa, ativo) FROM stdin;
61	Elionai	Elionai	\N	t
62	Edmilson de Mattos	Edmilson de Mattos	\N	t
3	Rui Maurity Ferreira Castro	Rui M. F. Castro	KGR	t
63	Elielson	Elielson	\N	t
64	Adalberto Maia Ferreira	Adalberto M. Ferreira	KGR	t
65	Josue Carneiro	Josue Carneiro	Rodotherm	t
27	Jonathas Sousa Nunes	Jonathas S. Nunes	KGR	t
66	Antonio Alesandro Silva Alberto	Antonio A. S. Alberto	\N	t
77	Wesley	Wesley	KGR	t
22	Jean Marques Pinho	Jean M. Pinho	KGR	t
67	Elenilson Lima Santos	Elenilson L. Santos	Transul	t
17	André Gonçalves Silverio	André G. Silverio	\N	f
16	Aparecido Domingues Xavier	Aparecido D. Xavier	\N	f
4	David do Nascimento Muniz	David N. Muniz	KGR	f
18	Evando Maciel da Silva	Evando M. Silva	KGR	f
26	Felipe Sousa	Felipe Sousa	\N	f
21	Helbert Antonio dos Santos	Helbert A. Santos	\N	f
20	Iranilson Cunha Aroucha	Iranilson C. Aroucha	KGR	f
2	José dos Reis Souza	José R. Souza	KGR	f
1	Mauricio Almeida de Souza	Mauricio A. Souza	KGR	f
10	Vitor Hugo Rodrigues de Freitas	Vitor H. R. Freitas	\N	f
11	Luiz Carlos da Silva	Luiz C. Silva	\N	f
12	Walter Pereira Rodrigues	Walter P. Rodrigues	KGR	f
13	Júlio Ranilo Santos Morais	Júlio R. S. Morais	KGR	f
14	Leandro Alves Araújo	Leandro A. Araújo	Reuse	f
24	Zaqueu Plin da Conceição	Zaqueu P. Conceição	\N	f
15	Marcos José Martins Costa	Marcos J. M. Costa	\N	f
29	Hygo	Hygo	\N	t
30	Daniel Martins Cardoso	Daniel M. Cardoso	Transul	t
33	Wilson Campos Amorim	Wilson C. Amorim	Transul	t
34	Emilio Gempka	Emilio Gempka	\N	t
35	Severino Isaac Batista dos Santos	Severino I. B. Santos	\N	t
36	Cleiton Oliveira da Silva	Cleiton O. Silva	\N	t
39	Fabricio de Souza Lima	Fabricio S. Lima	\N	t
8	Ricardo Leal Silva	Ricardo L. Silva	TASA	t
40	Edson Soares de Moura	Edson S. Moura	\N	t
41	Emerson Luiz Simões	Emerson L. Simões	Transul	t
42	Gustavo Carvalho Rocha	Gustavo C. Rocha	\N	t
43	Mateus dos Santos Nascimento	Mateus S. Nascimento	Transul	t
44	Carlos David Dutra Gomes	Carlos D. D. Gomes	Transul	t
45	Adilson de Melo Silva	Adilson M. Silva	\N	t
46	Wendol Lima Barbosa dos Santos	Wendol L. B. Santos	KGR	t
47	Fabio Dutra Gomes	Fabio D. Gomes	\N	t
48	Carlos Gustavo	Carlos Gustavo	\N	t
9	Albino	Albino	Reuse	t
53	Hidelmario Menezes Lima	Hidelmario M. Lima	\N	t
55	Natanael	Natanael	\N	t
56	Messias Alves da Silva	Messias A. Silva	\N	t
57	Juliano Cesar Paulino Alves	Juliano C. P. Alves	\N	t
58	Rodrigo de Jesus	Rodrigo de Jesus	\N	t
59	Ageu Fernandes Alves	Ageu F. Alves	Transul	t
60	Lindon	Lindon	Reuse	t
69	Israel Miranda	Israel Miranda	\N	t
70	Ruan	Ruan	\N	t
71	Paulo	Paulo	\N	t
72	Jone	Jone	\N	t
73	Erilson de Araujo Lima	Erilson A. Lima	\N	t
74	Edcarlos Paixao Macedo	Edcarlos P. Macedo	KGR	t
75	Valdieni	Valdieni	\N	t
76	Eduardo dos Santos Campos	Eduardo dos S. Campos	KGR	t
68	Andnilson da Silva Sarafim	Andnilson da S. Sarafim	KGR	t
54	Antonio Wilson da Conceição	Antonio W da. Conceição	Transul	t
31	Cristiano dos Reis Silva	Cristiano dos R. Silva	Transul	t
52	Elissando Correa de Sales	Elissando C de. Sales	KGR	f
6	Evandro Jesus de Oliveira	Evandro J. de Oliveira	KGR	t
32	Francinaldo Leão da Silva	Francinaldo L. da Silva	Transul	t
50	Gilson Ribeiro dos Santos	Gilson R. dos Santos	Transul	t
49	Jose Alberto Gomes da Silva	Jose A. G. da Silva	Transul	t
25	Luciano da Silva Menedes	Luciano da S. Menedes	KGR	t
19	Mateus da Silva Araújo	Mateus da S. Araújo	KGR	t
37	Olimpio Ferreira de Oliveira	Olimpio F. de Oliveira	Transul	t
7	Rafael da Silva Bezerra	Rafael da S. Bezerra	KGR	t
28	Rivaldo Alves de Sousa	Rivaldo A. de Sousa	KGR	t
38	Thiago Nascimento de Araujo	Thiago N. de Araujo	Transul	t
23	Wanderson Gleyson Maia de Souza	Wanderson G. M. de Souza	KGR	f
78	Cassiano	Cassiano	Sucatem	t
79	Eduardo	Eduardo	\N	t
80	Taylor	Taylor	KGR	t
81	João Miguel Ferreira Fernandes	João M. F. Fernandes	\N	t
82	Wellington Pereira da Silva	Wellington P. da Silva	\N	t
83	Luiz Jose Pereira da Silva	Luiz J. P. da Silva	\N	t
84	Thalyson	Thalyson	TASA	t
85	Rubens	Rubens	\N	t
86	Darcio	Darcio	\N	t
87	Thiago Lucas Fraga Leitao	Thiago L. F. Leitao	\N	t
\.


--
-- Data for Name: movimentações; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public."movimentações" (id, data, origem, transporte, placa, motorista) FROM stdin;
2	2025-07-01	Sotreq - Parauapebas	KGR - Base Matriz	RWT4E53	Walter P. Rodrigues
3	2025-07-01	KGR - Pátio 2	KGR - Base Matriz	RWW7D96	Mauricio A. Souza
4	2025-07-01	Civil Master	KGR - Base Matriz	NSZ4472	José R. Souza
7	2025-07-03	Plangecon	KGR - Base Matriz	NSZ4472	José R. Souza
8	2025-07-03	Posto Alex	KGR - Base Matriz	SCA9I45	David N. Muniz
9	2025-07-04	Rip - Escritório	KGR - Base Matriz	RWW7D96	Mauricio A. Souza
10	2025-07-04	Aena	KGR - Base Matriz	SCA9I45	David N. Muniz
11	2025-07-04	Traterra	KGR - Base Matriz	NSZ4472	José R. Souza
14	2025-07-07	Esco	KGR - Base Matriz	NSZ4472	Júlio R. S. Morais
15	2025-07-07	Sotreq - Canaã	KGR - Base Matriz	SCA9I45	David N. Muniz
16	2025-07-07	Armac	KGR - Base Matriz	NSZ4472	Júlio R. S. Morais
18	2025-07-08	Sotreq - Canaã	KGR - Base Matriz	SCA9I45	David N. Muniz
19	2025-07-08	Giya	KGR - Base Matriz	RWW7D96	Mauricio A. Souza
20	2025-07-09	Civil Master	KGR - Base Matriz	NSZ4472	José R. Souza
23	2025-07-09	State Grid	KGR - Base Matriz	RWW7D96	Mauricio A. Souza
22	2025-07-09	Vale - Salobo	KGR - Base Matriz	NSZ4472	José R. Souza
24	2025-07-09	FLSmidth	KGR - Base Matriz	SCA9I45	Júlio R. S. Morais
25	2025-07-09	Sandvik	KGR - Base Matriz	SCA9I45	Júlio R. S. Morais
26	2025-07-10	Epiroc	KGR - Base Matriz	RWW7D96	Mauricio A. Souza
27	2025-07-10	Canopus Veículos	KGR - Base Matriz	RWW7D96	Mauricio A. Souza
28	2025-07-10	Geosol	KGR - Base Matriz	MWI4I17	Rui M. F. Castro
29	2025-07-10	Esco	KGR - Base Matriz	RWW7D96	Mauricio A. Souza
30	2025-07-10	Vale - Salobo	KGR - Base Matriz	NSZ4472	José R. Souza
31	2025-07-11	FLSmidth	KGR - Base Matriz	NSZ4472	José R. Souza
33	2025-07-11	Esco	KGR - Base Matriz	SCA9I45	Júlio R. S. Morais
35	2025-07-14	Sotreq - Parauapebas	KGR - Base Matriz	SCA9I45	David N. Muniz
36	2025-07-14	Esco	KGR - Base Matriz	RWW7D96	Mauricio A. Souza
37	2025-07-14	Plangecon	KGR - Base Matriz	SCA9I45	David N. Muniz
38	2025-07-14	Armac	KGR - Base Matriz	MWI4I17	Rui M. F. Castro
39	2025-07-15	Ômega Service	KGR - Base Matriz	RWW7D96	Mauricio A. Souza
40	2025-07-15	Condomínio Nova Vida	KGR - Base Matriz	NSZ4472	Júlio R. S. Morais
41	2025-07-15	Intertek	KGR - Base Matriz	NSZ4472	Júlio R. S. Morais
42	2025-07-15	Geominas	KGR - Base Matriz	NSZ4472	Júlio R. S. Morais
43	2025-07-15	KGR - Pátio 2	KGR - Base Matriz	RWW7D96	Mauricio A. Souza
44	2025-07-16	Geosol	KGR - Base Matriz	SCA9I45	David N. Muniz
6	2025-07-02	Epiroc	KGR - Base Matriz	NSZ4472	José R. Souza
46	2025-07-17	Geosol	KGR - Base Matriz	MWI4I17	Rui M. F. Castro
13	2025-07-07	Partage Shopping	KGR - Base Matriz	RWZ9B70	Evandro J. de Oliveira
32	2025-07-11	Sotreq - Parauapebas	KGR - Base Matriz	RWZ9B70	Evandro J. de Oliveira
1	2025-07-01	Frigol	KGR - Base Matriz	JBH0E45	Rafael da S. Bezerra
12	2025-07-04	Sotreq - Parauapebas	KGR - Base Matriz	JBH0E45	Rafael da S. Bezerra
21	2025-07-09	Sotreq - Parauapebas	KGR - Base Matriz	JBH0E45	Rafael da S. Bezerra
45	2025-07-17	Sotreq - Parauapebas	KGR - Base Matriz	JBH0E45	Rafael da S. Bezerra
5	2025-07-01	Corex - Antas Norte	KGR - Base Matriz	SCA9I45	David N. Muniz
17	2025-07-07	Corex - Antas Norte	KGR - Base Matriz	RWW7D96	Mauricio A. Souza
34	2025-07-14	Corex - Antas Norte	KGR - Base Matriz	RWW7D96	Mauricio A. Souza
\.


--
-- Data for Name: pesagens; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.pesagens (id, data, cliente, motorista, placa, "responsável", "resíduo", pb, tara, mtr, os, entrada, "adição") FROM stdin;
89	2025-07-09	Vale - Salobo	José R. Souza	NSZ4472	Willian W. V. Oliveira	Madeira	11210	9930	\N	9802	t	2xCaçamba
95	2025-07-10	Canopus Veículos	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	Misto	12550	12510	\N	9781	t	\N
98	2025-07-10	Vale - Salobo	José R. Souza	NSZ4472	Willian W. V. Oliveira	Madeira	10620	10110	\N	9811	t	2xCaçamba
124	2025-07-22	Partage Shopping	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Papelão	14530	11700	\N	9874	t	Gaiola
118	2025-07-17	Sotreq - Parauapebas	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Madeira	15130	13240	\N	9847	t	CR924
1190	2026-04-01	Sandvik	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Papelão	12950	12770	\N	2358	t	\N
109	2025-07-15	Armac	Rui M. F. Castro	MWI4I17	Willian W. V. Oliveira	Misto	5210	4880	\N	9828	t	\N
103	2025-07-14	Corex - Antas Norte	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	Misto	13660	13450	\N	9817	t	\N
113	2025-07-15	Intertek	Júlio R. S. Morais	NSZ4472	Willian W. V. Oliveira	Misto	12460	9360	\N	9834	t	1xCaçamba
128	2025-07-21	Rip - Galpão	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	10130	9840	\N	9857	t	\N
111	2025-07-15	Ômega Service	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	RCC	15960	12370	\N	9836	t	1xCaçamba
157	2025-07-29	Sotreq - Parauapebas	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Madeira	15370	13000	\N	9906	t	CR924
115	2025-07-15	KGR - Pátio 2	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	Misto	13680	12590	\N	9837	t	2xCaçamba
120	2025-07-18	Giya	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	RCC	24590	13100	\N	9848	t	2xCaçamba
122	2025-07-18	Aena	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto	7290	6770	\N	9815	t	\N
130	2025-07-23	Corex - Antas Norte	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	Misto	13700	13040	\N	9877	t	2xCaçamba
126	2025-07-22	Hidral Press	Rui M. F. Castro	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	6000	5380	\N	9866	t	\N
140	2025-07-24	Leopel	Marcos J. M. Costa	JBW1D50	Willian W. V. Oliveira	Fardo de Papelão	38340	26500	\N	\N	f	SCX6I33
10	2025-06-13	Energisa	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Madeira	7050	6860	\N	9686	t	\N
132	2025-07-24	Sotreq - Canaã	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Borracha Industrial	9820	9340	\N	9869	t	\N
11	2025-06-13	Energisa	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto	6860	6720	\N	9686	t	\N
12	2025-06-13	Rip - Galpão	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	10610	9670	\N	9689	t	\N
14	2025-06-16	Rip - Galpão	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	10540	9950	\N	9694	t	\N
134	2025-07-24	Sotreq - Canaã	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto	9220	9090	\N	9869	t	\N
5	2025-06-12	Geominas	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Caixa de Gordura	7430	6930	\N	9678	t	\N
136	2025-07-24	Auto Posto Vale Verde Filial	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto de CSAO	8630	6870	\N	9871	t	\N
138	2025-07-24	C.A.W.	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	RCC	14510	12340	\N	9878	t	KM54
23	2025-06-18	FLSmidth	José R. Souza	NSZ4472	Willian W. V. Oliveira	Madeira	11110	10710	\N	9704	t	\N
4	2025-06-12	Civil Master	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	10610	9920	\N	9674	t	\N
24	2025-06-18	FLSmidth	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	10710	10400	\N	9704	t	\N
17	2025-06-16	Intertek	José R. Souza	NSZ4472	Willian W. V. Oliveira	Pó de Amostra	13010	9520	\N	9695	t	\N
144	2025-07-25	Sandvik	José R. Souza	NSZ4472	Willian W. V. Oliveira	Papelão	10710	10440	\N	9890	t	\N
142	2025-07-25	FLSmidth	Júlio R. S. Morais	NSZ4472	Willian W. V. Oliveira	Misto	10690	10390	\N	9883	t	Plático(180kg)/Papelão(120kg)
28	2025-06-18	FLSmidth	José R. Souza	NSZ4472	Willian W. V. Oliveira	Plástico	10580	10360	\N	9711	t	\N
22	2025-06-18	CKTR	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	10280	9650	\N	9708	t	\N
1168	2026-03-30	Sotreq - Canaã	Jonathas S. Nunes	SCA9I45	Willian W. V. Oliveira	Papelão	8420	7954	\N	2227	t	Desconto aplicado 304kg outros resíduos
148	2025-07-28	Canopus Veículos	José R. Souza	RWW7D96	Willian W. V. Oliveira	Misto	12550	12370	\N	9853	t	\N
155	2025-07-29	PA PME Gabinete do Comando Geral	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	10450	9710	\N	9902	t	\N
151	2025-07-29	IPC	Aparecido D. Xavier	AVP9150	Willian W. V. Oliveira	Fardo de Plástico(Big Bag)	30370	18450	\N	\N	f	24xFardo-MFM0G35
153	2025-07-29	IPC	Aparecido D. Xavier	AVP9150	Willian W. V. Oliveira	Fardo de Plástico(Pet)	34840	31950	\N	\N	f	14xFardo-MFM0G35
101	2025-07-11	Litucera	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Misto	21320	13950	\N	\N	f	CR911
26	2025-06-18	Sandvik	José R. Souza	NSZ4472	Willian W. V. Oliveira	Papelão	10830	10690	\N	9710	t	\N
29	2025-06-18	FLSmidth	José R. Souza	NSZ4472	Willian W. V. Oliveira	Papelão	10360	10410	\N	9711	t	\N
161	2025-07-29	Corex - Antas Norte	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto de CSAO	9050	7520	\N	9898	t	\N
1234	2026-04-09	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Papel e Papelão	21970	19730	\N	\N	t	\N
1256	2026-04-13	IPC	Natanael	HWY4B60	Willian W. V. Oliveira	Plástico	12460	11540	\N	\N	f	PEAD 3 fardos
92	2025-07-09	FLSmidth	Júlio R. S. Morais	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	10360	8540	\N	9807	t	18xTambores
127	2025-07-23	Geosol	Rui M. F. Castro	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5520	5080	\N	9876	t	\N
105	2025-07-14	Sotreq - Parauapebas	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	7460	7070	\N	9823	t	\N
1281	2026-04-16	Geosol	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	12830	\N	\N	2551	t	\N
1169	2026-03-30	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	22710	19430	\N	\N	t	\N
90	2025-07-09	State Grid	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	Misto	13020	12370	\N	9800	t	1xCaçamba
32	2025-06-20	Aena	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto	7280	6520	\N	9666	t	\N
27	2025-06-18	Sandvik	José R. Souza	NSZ4472	Willian W. V. Oliveira	Madeira	10690	10190	\N	9710	t	\N
1191	2026-04-01	IPC	Antonio A. S. Alberto	OON4D23	Willian W. V. Oliveira	Plástico	26980	18560	\N	\N	f	\N
25	2025-06-18	Plangecon	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	Plástico	12530	12390	\N	9712	t	\N
7	2025-06-12	KGR - Pátio 2	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	11020	9980	\N	\N	t	\N
13	2025-06-13	Leopel	Vitor H. R. Freitas	SDN3C91	Willian W. V. Oliveira	Fardo de Papelão	38370	21170	\N	\N	f	\N
39	2025-06-26	Litucera	Walter P. Rodrigues	RWT4E53	Willian W. V. Oliveira	Misto	24990	13480	\N	\N	f	CR913
34	2025-06-23	FLSmidth	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	10770	10480	\N	9728	t	\N
35	2025-06-23	FLSmidth	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	10970	10400	\N	9728	t	\N
99	2025-07-11	FLSmidth	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	10060	9440	\N	9818	t	1xCaçamba
1335	2026-04-24	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico Rígido	21790	19610	\N	\N	t	\N
15	2025-06-16	Corex - Antas Norte	Albino	SZM0B25	Willian W. V. Oliveira	Sucata Metálica Ferrosa	24390	15280	\N	\N	t	Garra
65	2025-07-03	Posto Alex	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto de CSAO	7610	7020	\N	9773	t	\N
3	2025-06-12	IPC	Luiz C. Silva	GYZ7278	Willian W. V. Oliveira	Fardo de Plástico(PEAD)	23560	21300	151025706771	\N	f	\N
2	2025-06-12	IPC	Luiz C. Silva	GYZ7278	Willian W. V. Oliveira	Fardo de Plástico(Rígido)	21300	20650	151025706771	\N	f	\N
1	2025-06-12	IPC	Luiz C. Silva	GYZ7278	Willian W. V. Oliveira	Fardo de Plástico(Pet)	20650	16840	151025706771	\N	f	\N
33	2025-06-20	Geosol	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	7000	6830	\N	9714	t	\N
1235	2026-04-09	Canopus Veículos	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	12700	12460	\N	2456	t	\N
382	2025-09-23	C.A.W.	Luciano da S. Menedes	MWI4I17	Willian W. V. Oliveira	Madeira	5700	5040	\N	10187	t	\N
1257	2026-04-13	IPC	\N	\N	Willian W. V. Oliveira	Plástico	5110	4890	\N	\N	f	PP branco 1 fardo
1282	2026-04-16	Ômega Service	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	9070	8060	\N	2552	t	\N
40	2025-06-26	FLSmidth	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	RCC	22010	13370	\N	9744	t	\N
45	2025-06-27	Geominas	José R. Souza	NSZ4472	Willian W. V. Oliveira	Madeira	11070	10780	\N	9750	t	\N
46	2025-06-27	Geominas	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	10780	10070	\N	9750	t	\N
51	2025-06-27	Tecnoloc	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto de CSAO	8690	7110	\N	9751	t	\N
55	2025-07-01	KGR - Pátio 2	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	Misto	13580	12530	\N	9763	t	\N
56	2025-07-01	Civil Master	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	11110	9860	\N	9759	t	\N
9	2025-06-13	Corex - Antas Norte	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	Misto	13230	12630	\N	9680	t	\N
356	2025-09-16	Aena	Luciano da S. Menedes	MWI4I17	Willian W. V. Oliveira	Misto	5810	5080	\N	10147	t	\N
587	2025-11-14	Sandvik	Luciano da S. Menedes	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	7520	5480	\N	10455	t	\N
592	2025-11-17	Hidral Press	Luciano da S. Menedes	SZJ0E10	Willian W. V. Oliveira	Misto	13060	12720	\N	10457	t	\N
37	2025-06-25	Corex - Antas Norte	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	Misto	13790	13000	\N	9734	t	\N
593	2025-11-17	Canopus Veículos	Luciano da S. Menedes	SZJ0E10	Willian W. V. Oliveira	Misto	12360	12260	\N	10428	t	\N
1213	2026-04-10	Litucera	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Misto	25220	13510	\N	\N	f	CR920
598	2025-11-17	Vale - S11D	Luciano da S. Menedes	RWW7D96	Willian W. V. Oliveira	Misto	12860	12190	\N	\N	t	\N
61	2025-07-02	Epiroc	José R. Souza	NSZ4472	Willian W. V. Oliveira	Papelão	10370	9940	\N	9766	t	\N
20	2025-06-17	Tasa Lubrificantes	Ricardo L. Silva	JUQ7J53	Willian W. V. Oliveira	Óleo	11500	9630	\N	\N	f	\N
36	2025-06-24	Geominas	Rui M. F. Castro	MWI4I17	Willian W. V. Oliveira	Pneu	5630	4930	\N	9720	t	\N
66	2025-07-04	Rip - Escritório	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	Misto	12730	12520	\N	9775	t	\N
67	2025-07-04	Aena	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto	7260	6770	\N	9735	t	\N
62	2025-07-03	Plangecon	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	10020	9820	\N	9769	t	\N
63	2025-07-03	Plangecon	José R. Souza	NSZ4472	Willian W. V. Oliveira	Plástico	9820	9780	\N	9769	t	\N
599	2025-11-17	Vale - S11D	Luciano da S. Menedes	RWW7D96	Willian W. V. Oliveira	Misto	12800	12350	\N	\N	t	\N
54	2025-07-01	Sotreq - Parauapebas	Walter P. Rodrigues	RWT4E53	Willian W. V. Oliveira	Madeira	15960	13340	\N	9772	t	CR924
58	2025-07-01	Corex - Antas Norte	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Baterias	9880	9140	\N	9762	t	\N
16	2025-06-16	Corex - Antas Norte	Leandro A. Araújo	SZU3D98	Willian W. V. Oliveira	Sucata Metálica Ferrosa	26000	15110	\N	\N	t	\N
68	2025-07-04	Traterra	José R. Souza	NSZ4472	Willian W. V. Oliveira	Papelão	10700	10660	\N	9777	t	\N
69	2025-07-04	Traterra	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	10660	10080	\N	9777	t	\N
1170	2026-03-30	Sotreq - Canaã	Jonathas S. Nunes	SCA9I45	Willian W. V. Oliveira	Plástico	7650	7540	\N	2277	t	\N
94	2025-07-10	Epiroc	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	Papelão	13140	12900	\N	9809	t	\N
75	2025-07-07	Sotreq - Canaã	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Plástico	8270	8200	\N	9786	t	\N
74	2025-07-07	Esco	Júlio R. S. Morais	NSZ4472	Willian W. V. Oliveira	Madeira	9880	9650	\N	9789	t	\N
77	2025-07-07	Sotreq - Canaã	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Madeira	8200	7920	\N	9786	t	\N
78	2025-07-07	Sotreq - Canaã	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto	7920	7180	\N	9786	t	\N
79	2025-07-07	Sotreq - Canaã	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Papelão	7180	6770	\N	9786	t	\N
76	2025-07-07	Armac	Júlio R. S. Morais	NSZ4472	Willian W. V. Oliveira	Madeira	9650	9380	\N	9790	t	\N
97	2025-07-10	Esco	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	RCC	16980	12590	\N	9814	t	1xCaçamba
82	2025-07-08	Sotreq - Canaã	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto	9030	7720	\N	9798	t	\N
83	2025-07-08	Sotreq - Canaã	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Madeira	7720	6770	\N	9798	t	\N
84	2025-07-08	Giya	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	Misto	12820	12680	\N	9795	t	\N
145	2025-07-25	Sandvik	José R. Souza	NSZ4472	Willian W. V. Oliveira	Madeira	10440	10110	\N	9890	t	\N
600	2025-11-17	Vale - S11D	Luciano da S. Menedes	RWW7D96	Willian W. V. Oliveira	Misto	12820	12270	\N	\N	t	\N
86	2025-07-08	Sotreq - Canaã	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Borracha Industrial	9570	9030	\N	9798	t	\N
87	2025-07-09	Civil Master	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	11250	9950	\N	9801	t	\N
1366	2026-07-22	Votorantim	Wesley	RRQ8D06	Willian W. V. Oliveira	Cavaco	51080	22480	\N	\N	f	\N
106	2025-07-14	Esco	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	Madeira	12690	12300	\N	9827	t	1xCaçamba
1192	2026-04-01	Geosol	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	14530	12580	\N	2359	t	\N
1237	2026-04-09	Vale - Mina de Carajás	Francinaldo L. da Silva	PTJ6212	Willian W. V. Oliveira	Papel e Papelão	20470	17610	\N	\N	t	\N
112	2025-07-15	Condomínio Nova Vida	Júlio R. S. Morais	NSZ4472	Willian W. V. Oliveira	Misto	9990	9360	\N	9822	t	1xCaçamba
110	2025-07-15	Ômega Service	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	RCC	22770	13240	\N	9836	t	2xCaçamba
116	2025-07-16	Geosol	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto de CSAO	8070	7040	\N	9840	t	\N
114	2025-07-15	Geominas	Júlio R. S. Morais	NSZ4472	Willian W. V. Oliveira	Misto	9550	9420	\N	9838	t	1xCaçamba
119	2025-07-17	Geosol	Rui M. F. Castro	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	6200	5360	\N	9843	t	\N
123	2025-07-22	Condomínio Nova Vida	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	10280	9520	\N	9850	t	1xCaçamba
125	2025-07-22	Geosol	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	10980	10120	\N	9868	t	2xCaçamba
1214	2026-04-07	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	21200	19300	\N	\N	t	\N
129	2025-07-21	C.A.W.	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	RCC	13910	12630	\N	9856	t	KM738
131	2025-07-24	Sotreq - Canaã	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Papelão	10370	9820	\N	9869	t	\N
133	2025-07-24	Sotreq - Canaã	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Plástico	9340	9300	\N	9869	t	\N
135	2025-07-24	Posto Boa Ventura	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto de CSAO	9090	8630	\N	9872	t	\N
137	2025-07-24	ISL Centro Canaã	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto de CSAO	6870	6610	\N	9870	t	\N
139	2025-07-24	CKTR	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	Misto	12990	12340	\N	9881	t	\N
141	2025-07-25	FLSmidth	Júlio R. S. Morais	NSZ4472	Willian W. V. Oliveira	Misto	10920	9650	\N	9883	t	\N
149	2025-07-28	Esco	Júlio R. S. Morais	RWW7D96	Willian W. V. Oliveira	RCC	14490	12420	\N	9897	t	\N
154	2025-07-29	Condomínio Nova Vida	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	11090	10450	\N	9891	t	\N
158	2025-07-29	Civil Master	Rui M. F. Castro	MWI4I17	Willian W. V. Oliveira	Misto	5790	5750	\N	9904	t	\N
152	2025-07-29	IPC	Aparecido D. Xavier	AVP9150	Willian W. V. Oliveira	Fardo de Plástico(Rígido)	31950	30370	\N	\N	f	12xFardo-MFM0G35
156	2025-07-29	Armac	José R. Souza	NSZ4472	Willian W. V. Oliveira	Madeira	10070	9550	\N	9903	t	\N
160	2025-07-29	Armac	Rui M. F. Castro	MWI4I17	Willian W. V. Oliveira	Misto	5270	5100	\N	9905	t	\N
1283	2026-04-17	Aena	\N	MWI4I17	Willian W. V. Oliveira	Misto	5620	5070	\N	2566	t	\N
1258	2026-04-13	IPC	Natanael	HWY4B60	Willian W. V. Oliveira	Plástico	14860	12680	\N	\N	f	IBC
73	2025-07-07	Partage Shopping	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Papelão	14630	11690	\N	9787	t	Gaiola
1320	2026-04-23	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico Maleável	21480	19640	\N	\N	t	\N
1304	2026-04-22	Condomínio Nova Vida	Andnilson da S. Sarafim	RWW7D96	Willian W. V. Oliveira	Misto	13780	12390	\N	2599	t	\N
100	2025-07-11	Sotreq - Parauapebas	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Madeira	15140	12640	\N	9821	t	CR924
601	2025-11-17	Vale - S11D	Luciano da S. Menedes	RWW7D96	Willian W. V. Oliveira	Misto	13050	12430	\N	\N	t	\N
602	2025-11-17	Vale - S11D	Luciano da S. Menedes	RWW7D96	Willian W. V. Oliveira	Misto	12940	12250	\N	\N	t	\N
638	2025-11-24	FLSmidth	Luciano da S. Menedes	NSZ4472	Willian W. V. Oliveira	Madeira	11150	10710	\N	10495	t	\N
80	2025-07-07	Corex - Antas Norte	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	Misto	13490	13000	\N	9784	t	2xCaçamba
107	2025-07-14	Plangecon	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	7640	6840	\N	9829	t	\N
159	2025-07-29	Armac	Rui M. F. Castro	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5750	5270	\N	9905	t	\N
1171	2026-03-30	Sotreq - Canaã	Jonathas S. Nunes	SCA9I45	Willian W. V. Oliveira	Misto	7540	7360	\N	2277	t	\N
1193	2026-04-01	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	20550	19410	\N	\N	t	\N
1215	2026-04-07	Condomínio Nova Vida	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13600	12500	\N	2412	t	\N
1269	2026-04-15	Alterosa Pneus	Luciano da S. Menedes	PRZ3D34	Willian W. V. Oliveira	Madeira	25020	13790	\N	\N	f	\N
1259	2026-04-13	Geosol	Andnilson da S. Sarafim	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	7770	4890	\N	2493	t	\N
1238	2026-04-09	Agropecuária Oliveira	Israel Miranda	SVX5B88	Willian W. V. Oliveira	\N	45490	16520	\N	\N	f	Pesagem para terceiro / R$ 50 pagos em espécie na entrada
616	2025-11-19	Sotreq - Parauapebas	Luciano da S. Menedes	PEM4D23	Willian W. V. Oliveira	Madeira	15620	13050	\N	10480	t	\N
1305	2026-04-22	Esco	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Madeira	13670	12800	\N	2602	t	\N
1284	2026-04-17	PA PME Gabinete do Comando Geral	Andnilson da S. Sarafim	NSZ4472	Willian W. V. Oliveira	Misto	10670	10380	\N	2568	t	\N
1319	2026-04-23	Vale - Mina de Carajás	Cristiano dos R. Silva	RSF0G21	Willian W. V. Oliveira	Papelão	24030	21150	\N	\N	t	\N
188	2025-08-05	CCBN	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	RCC	15010	12530	\N	9927	t	\N
163	2025-07-30	Geosol	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	Misto	14690	13060	\N	9908	t	\N
165	2025-07-30	IPC	André G. Silverio	ESU9B91	Willian W. V. Oliveira	Fardo de Plástico(Maleável)	27530	17100	\N	\N	f	22xFardo-CPJ0390
164	2025-07-30	Rip - Escritório	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	10060	9840	\N	9909	t	\N
190	2025-08-07	Partage Shopping	Marcos J. M. Costa	RWW7D96	Willian W. V. Oliveira	Orgânico	14550	13020	\N	9939	t	\N
167	2025-07-30	IPC	André G. Silverio	ESU9B91	Willian W. V. Oliveira	Fardo de Plástico(Big Bag)	33220	29780	\N	\N	f	7xFardo-CPJ0390
168	2025-07-30	IPC	André G. Silverio	ESU9B91	Willian W. V. Oliveira	Fardo de Plástico(PEAD)	34240	33220	\N	\N	f	12xFardo-CPJ0390
166	2025-07-30	IPC	André G. Silverio	ESU9B91	Willian W. V. Oliveira	Fardo de Plástico(PS)	29780	27530	\N	\N	f	13xFardo-CPJ0390
169	2025-07-30	IPC	André G. Silverio	ESU9B91	Willian W. V. Oliveira	Fardo de Plástico(Pet)	36000	34240	\N	\N	f	10xFardo-CPJ0390
210	2025-08-14	Friboi Frigorifico JBS	Evandro J. de Oliveira	RWT4E53	Willian W. V. Oliveira	Cavaco	46110	21300	\N	\N	f	CR910 & CR922
639	2025-11-24	FLSmidth	Luciano da S. Menedes	NSZ4472	Willian W. V. Oliveira	Misto	9930	9650	\N	10495	t	\N
174	2025-07-31	Canopus Veículos	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	9640	9580	\N	9894	t	\N
175	2025-07-31	Traterra	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	10220	9610	\N	9915	t	\N
624	2025-11-17	Vale - S11D	Luciano da S. Menedes	RWW7D96	Willian W. V. Oliveira	Misto	12940	12190	\N	\N	t	\N
632	2025-11-24	Canopus Veículos	Luciano da S. Menedes	NSZ4472	Willian W. V. Oliveira	Misto	9630	9480	\N	10487	t	\N
633	2025-11-24	Traterra	Luciano da S. Menedes	NSZ4472	Willian W. V. Oliveira	Misto	9860	9500	\N	10493	t	\N
189	2025-08-06	Corex - Antas Norte	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	Misto	13930	13060	\N	9937	t	\N
636	2025-11-24	Geosol	Luciano da S. Menedes	NSZ4472	Willian W. V. Oliveira	Misto	11190	10070	\N	10494	t	\N
172	2025-07-31	CCBN	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	Misto	14070	13770	\N	9913	t	\N
173	2025-07-31	CCBN	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	Madeira	13310	12290	\N	9913	t	\N
179	2025-08-01	Aena	Mauricio A. Souza	MWI4I17	Willian W. V. Oliveira	Misto	5650	5120	\N	9901	t	\N
642	2025-11-25	Condomínio Nova Vida	Luciano da S. Menedes	NSZ4472	Willian W. V. Oliveira	Misto	10520	9610	\N	10488	t	\N
643	2025-11-25	Aena	Luciano da S. Menedes	MWI4I17	Willian W. V. Oliveira	Misto	5440	5070	\N	10432	t	\N
181	2025-08-04	Geominas	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	11190	9540	\N	9923	t	\N
648	2025-11-25	CCBN	Luciano da S. Menedes	MWI4I17	Willian W. V. Oliveira	Misto	5940	5100	\N	10502	t	\N
183	2025-08-04	Epiroc	José R. Souza	NSZ4472	Willian W. V. Oliveira	Papelão	10580	10360	\N	9924	t	\N
184	2025-08-04	Epiroc	José R. Souza	NSZ4472	Willian W. V. Oliveira	Papelão	9560	9360	\N	9924	t	\N
180	2025-08-04	Apaut	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	11270	9420	\N	9924	t	\N
185	2025-08-04	Geosol	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto de CSAO	9290	7160	\N	9926	t	Beira Rio
186	2025-08-05	Condomínio Nova Vida	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	10080	9570	\N	9919	t	\N
187	2025-08-05	CCBN	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	Madeira	13480	12680	\N	9927	t	\N
206	2025-08-12	Frigol	Mateus da S. Araújo	PRZ3D34	Willian W. V. Oliveira	Plástico	17020	13830	\N	\N	t	\N
191	2025-08-07	Litucera	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Misto	27420	13450	\N	\N	f	CR911
195	2025-08-07	Vale - Salobo	José R. Souza	NSZ4472	Willian W. V. Oliveira	Madeira	10550	9870	\N	9938	t	\N
196	2025-08-08	Canopus Veículos	Marcos J. M. Costa	RWW7D96	Willian W. V. Oliveira	Misto	12820	12480	\N	9922	t	\N
198	2025-08-11	Partage Shopping	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	Misto	14590	13180	\N	9957	t	\N
201	2025-08-11	Partage Shopping	Evando M. Silva	PRZ3D34	Willian W. V. Oliveira	Papelão	15090	11930	\N	\N	t	\N
203	2025-08-12	Condomínio Nova Vida	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	Misto	13200	12540	\N	9952	t	\N
204	2025-08-12	Partage Shopping	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	Misto	13560	13180	\N	9968	t	\N
202	2025-08-11	Partage Shopping	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	Misto	14560	13180	\N	9962	t	\N
205	2025-08-12	KGR - Pátio 2	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	Misto	14580	12740	\N	9961	t	\N
211	2025-08-14	Partage Shopping	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	10610	9960	\N	9978	t	\N
212	2025-08-14	Canopus Veículos	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	9670	9580	\N	9956	t	\N
213	2025-08-14	Aena	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto	7380	6830	\N	9955	t	\N
214	2025-08-18	Partage Shopping	José R. Souza	NSZ4472	Willian W. V. Oliveira	Orgânico	11600	9930	\N	9983	t	\N
215	2025-08-18	Partage Shopping	José R. Souza	NSZ4472	Willian W. V. Oliveira	Orgânico	9880	9410	\N	9884	t	\N
217	2025-08-18	Geominas	Mauricio A. Souza	MWI4I17	Willian W. V. Oliveira	Misto	5180	5080	\N	9965	t	\N
218	2025-08-18	FLSmidth	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	11330	11150	\N	9986	t	\N
219	2025-08-18	FLSmidth	José R. Souza	NSZ4472	Willian W. V. Oliveira	Plástico	9760	9690	\N	9986	t	\N
220	2025-08-18	FLSmidth	José R. Souza	NSZ4472	Willian W. V. Oliveira	Papelão	9770	9670	\N	9986	t	\N
656	2025-11-27	Auto Posto Vale Verde Filial	Luciano da S. Menedes	SCA9I45	Willian W. V. Oliveira	Misto de CSAO	8450	6610	\N	10513	t	\N
223	2025-08-18	Esco	José R. Souza	NSZ4472	Willian W. V. Oliveira	Madeira	10810	9850	\N	9989	t	\N
1172	2026-03-30	Sotreq - Canaã	Jonathas S. Nunes	SCA9I45	Willian W. V. Oliveira	Madeira	7360	6850	\N	2277	t	\N
225	2025-08-19	Tasa Lubrificantes	Ricardo L. Silva	JUQ7J53	Willian W. V. Oliveira	Óleo	11490	9850	\N	\N	f	\N
226	2025-08-19	Partage Shopping	José R. Souza	NSZ4472	Willian W. V. Oliveira	Orgânico	11010	9800	\N	9994	t	\N
1194	2026-04-01	Plangecon	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Papelão	12720	12640	\N	2361	t	\N
230	2025-08-19	Armac	Mauricio A. Souza	MWI4I17	Willian W. V. Oliveira	Misto	5240	4980	\N	9992	t	\N
232	2025-08-20	Partage Shopping	José R. Souza	NSZ4472	Willian W. V. Oliveira	Orgânico	10620	9790	\N	10004	t	\N
233	2025-08-20	Friboi Frigorifico JBS	Evando M. Silva	RWT4E53	Willian W. V. Oliveira	Cavaco	45910	21350	\N	\N	f	\N
234	2025-08-20	Geosol	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	11510	10090	\N	10005	t	\N
235	2025-08-20	Epiroc	José R. Souza	NSZ4472	Willian W. V. Oliveira	Papelão	10360	10020	\N	10007	t	\N
1239	2026-04-09	Vale - Serra Leste	Ageu F. Alves	RSF0G28	Willian W. V. Oliveira	Plástico	16520	15180	\N	\N	t	\N
238	2025-08-20	Epiroc	José R. Souza	NSZ4472	Willian W. V. Oliveira	Madeira	10100	9700	\N	10007	t	\N
239	2025-08-20	Epiroc	José R. Souza	NSZ4472	Willian W. V. Oliveira	Plástico	9700	9590	\N	10007	t	\N
240	2025-08-21	C.A.W.	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	RCC	16110	13840	\N	10015	t	KM60
241	2025-08-21	C.A.W.	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	RCC	13840	12330	\N	10013	t	KM54
242	2025-08-21	CCBN	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto	8120	6900	\N	10014	t	\N
243	2025-08-21	Condomínio Nova Vida	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	Misto	13400	12740	\N	10006	t	\N
244	2025-08-21	Canopus Veículos	José R. Souza	NSZ4472	Willian W. V. Oliveira	Papelão	9580	9370	\N	9982	t	\N
216	2025-08-18	Cerâmica Carajás	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Cavaco	43040	21500	\N	\N	f	CR909 & CR901
247	2025-08-21	Partage Shopping	José R. Souza	NSZ4472	Willian W. V. Oliveira	Orgânico	10750	9910	\N	10012	t	\N
250	2025-08-22	Geominas	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	Misto	4980	4910	\N	9991	t	\N
251	2025-08-25	Friboi Frigorifico JBS	Evando M. Silva	RWT4E53	Willian W. V. Oliveira	Cavaco	46920	22250	\N	\N	f	\N
252	2025-08-25	KGR - Pátio 2	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	11010	9750	\N	10029	t	\N
253	2025-08-25	CCBN	Mauricio A. Souza	MWI4I17	Willian W. V. Oliveira	Misto	5380	4950	\N	10031	t	\N
704	2025-12-09	Plangecon	Luciano da S. Menedes	RWW7D96	Willian W. V. Oliveira	Plástico	12660	12530	\N	995	t	\N
255	2025-08-25	Rip - Escritório	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	10100	9770	\N	10030	t	\N
262	2025-08-26	Traterra	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	9970	9460	\N	10036	t	\N
256	2025-08-26	Sotreq - Canaã	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto	7960	7690	\N	10028	t	\N
257	2025-08-26	Sotreq - Canaã	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Madeira	7560	6520	\N	10028	t	\N
1336	2026-07-16	Leopel	Valdieni	PRH5F99	Willian W. V. Oliveira	Papelão	36830	18670	\N	\N	f	\N
259	2025-08-26	PA PME Gabinete do Comando Geral	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	10790	10480	\N	10038	t	\N
260	2025-08-27	Friboi Frigorifico JBS	Evando M. Silva	RWT4E53	Willian W. V. Oliveira	Cavaco	47660	22250	\N	\N	f	\N
261	2025-08-26	Condomínio Nova Vida	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	9940	9440	\N	10023	t	\N
263	2025-08-26	Geominas	José R. Souza	NSZ4472	Willian W. V. Oliveira	Madeira	11830	11270	\N	10037	t	\N
264	2025-08-26	Geominas	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	10870	9560	\N	10037	t	\N
1260	2026-04-13	FLSmidth	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Papelão	13700	13490	\N	2494	t	\N
267	2025-08-27	Civil Master	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	11470	11350	\N	10045	t	\N
221	2025-08-18	Plangecon	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	8130	6840	\N	9977	t	\N
269	2025-08-28	Friboi Frigorifico JBS	Evando M. Silva	RWT4E53	Willian W. V. Oliveira	Cavaco	46870	22250	\N	\N	f	\N
228	2025-08-19	Friboi Frigorifico JBS	Iranilson C. Aroucha	PRZ3D34	Willian W. V. Oliveira	Cavaco	42580	21350	\N	\N	f	\N
222	2025-08-18	Litucera	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Misto	24060	12890	\N	\N	f	CR913
273	2025-08-28	Canopus Veículos	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	9590	9430	\N	10027	t	\N
275	2025-08-28	CCBN	Mauricio A. Souza	MWI4I17	Willian W. V. Oliveira	Sucata Metálica Ferrosa	5880	5160	\N	10048	t	\N
276	2025-08-28	CCBN	Mauricio A. Souza	MWI4I17	Willian W. V. Oliveira	Misto	5160	5110	\N	10048	t	\N
277	2025-08-28	CCBN	Mauricio A. Souza	MWI4I17	Willian W. V. Oliveira	Orgânico	5110	4990	\N	10048	t	\N
706	2025-12-09	Intertek	Luciano da S. Menedes	RWW7D96	Willian W. V. Oliveira	Misto	17470	12580	\N	1010	t	\N
707	2025-12-09	CKTR	Luciano da S. Menedes	RWW7D96	Willian W. V. Oliveira	Misto	13270	12580	\N	1013	t	\N
724	2025-12-12	Major Drilling	Luciano da S. Menedes	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5500	5320	\N	1048	t	\N
725	2025-12-12	Hidral Press	Luciano da S. Menedes	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5320	5060	\N	1047	t	\N
229	2025-08-19	Sotreq - Parauapebas	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Madeira	15540	13200	\N	\N	t	CR924
231	2025-08-19	Cerâmica Carajás	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Cavaco	43690	21500	\N	\N	f	\N
272	2025-08-28	Corex - Pedra Branca	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto de CSAO	10780	8340	\N	10044	t	\N
236	2025-08-20	Corex - Antas Norte	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	Misto	13600	13040	\N	10002	t	\N
278	2025-08-29	Aena	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto	7520	6880	\N	10035	t	\N
279	2025-08-29	CCBN	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	Madeira	12770	12300	\N	10050	t	\N
280	2025-08-29	CCBN	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	RCC	13310	12410	\N	10050	t	\N
282	2025-08-29	Frigol	Evando M. Silva	RWT4E53	Willian W. V. Oliveira	Plástico	15720	\N	\N	\N	t	\N
281	2025-08-29	Frigol	Evando M. Silva	RWT4E53	Willian W. V. Oliveira	Cinzas	16480	\N	\N	\N	t	\N
283	2025-09-01	Sandvik	José R. Souza	NSZ4472	Willian W. V. Oliveira	Papelão	10750	10520	\N	10064	t	\N
284	2025-09-01	Sandvik	José R. Souza	NSZ4472	Willian W. V. Oliveira	Madeira	10520	10030	\N	10064	t	\N
285	2025-09-01	CCBN	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto	7260	6870	\N	10062	t	\N
290	2025-09-02	Leopel	Helbert A. Santos	PWQ9J14	Willian W. V. Oliveira	Fardo de Papelão	40220	20170	\N	\N	f	34xFardo(G) & 3xFardo(P)
291	2025-09-02	Condomínio Nova Vida	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	10020	9330	\N	10057	t	\N
292	2025-09-03	Friboi Frigorifico JBS	Evando M. Silva	RWT4E53	Willian W. V. Oliveira	Cavaco	44830	22250	\N	\N	f	\N
1240	2026-04-10	Sotreq - Parauapebas	Luciano da S. Menedes	RWT4E53	Willian W. V. Oliveira	Madeira	16720	13690	\N	2469	t	\N
298	2025-09-04	Geosol	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	10970	10090	\N	10081	t	\N
300	2025-09-04	CCBN	Rui M. F. Castro	MWI4I17	Willian W. V. Oliveira	Madeira	5340	5240	\N	10082	t	\N
301	2025-09-04	CCBN	Rui M. F. Castro	MWI4I17	Willian W. V. Oliveira	Misto	5240	4940	\N	10082	t	\N
303	2025-09-04	Canopus Veículos	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	9890	9490	\N	10061	t	\N
304	2025-09-04	CKTR	José R. Souza	NSZ4472	Willian W. V. Oliveira	Misto	9970	9550	\N	10084	t	\N
305	2025-09-04	Epiroc	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	Papelão	13250	12910	\N	10083	t	\N
306	2025-09-04	Epiroc	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	Plástico	12850	12750	\N	10083	t	\N
307	2025-09-05	Friboi Frigorifico JBS	Evando M. Silva	RWT4E53	Willian W. V. Oliveira	Cavaco	46430	22250	\N	\N	f	\N
308	2025-09-05	Tecnogera	Rui M. F. Castro	MWI4I17	Willian W. V. Oliveira	Misto	5700	5310	\N	10093	t	\N
1195	2026-04-01	Plangecon	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Plástico	12640	12460	\N	2361	t	\N
310	2025-09-08	CCBN	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto	7370	7000	\N	10109	t	\N
311	2025-09-08	CCBN	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Madeira	7000	6810	\N	10109	t	\N
734	2025-12-16	Virtu GNL - Parauapebas	Luciano da S. Menedes	MWI4I17	Willian W. V. Oliveira	Papelão	5240	5190	\N	1077	t	\N
313	2025-09-04	Armac	Rui M. F. Castro	MWI4I17	Willian W. V. Oliveira	Misto	5670	5240	\N	10086	t	\N
314	2025-09-04	Armac	Rui M. F. Castro	MWI4I17	Willian W. V. Oliveira	Papelão	5240	5180	\N	10086	t	\N
315	2025-09-09	Hidral Press	Rui M. F. Castro	RWW7D96	Willian W. V. Oliveira	Misto	12640	12160	\N	10113	t	\N
316	2025-09-09	Intertek	Rui M. F. Castro	RWW7D96	Willian W. V. Oliveira	Misto	15640	12260	\N	10115	t	\N
317	2025-09-09	Condomínio Nova Vida	Rui M. F. Castro	RWW7D96	Willian W. V. Oliveira	Misto	13310	12320	\N	10095	t	\N
318	2025-09-09	FLSmidth	Rui M. F. Castro	RWW7D96	Willian W. V. Oliveira	Misto	12510	12360	\N	10116	t	\N
319	2025-09-09	FLSmidth	Rui M. F. Castro	RWW7D96	Willian W. V. Oliveira	Madeira	13320	12540	\N	10116	t	\N
320	2025-09-09	Partage Shopping	Evando M. Silva	RWT4E53	Willian W. V. Oliveira	Papelão	13850	11790	\N	10117	t	\N
321	2025-09-09	Cerâmica Carajás	Evando M. Silva	RWT4E53	Willian W. V. Oliveira	Cavaco	47180	22250	\N	\N	f	\N
323	2025-09-10	Friboi Frigorifico JBS	Evando M. Silva	RWT4E53	Willian W. V. Oliveira	Cavaco	48760	21190	\N	\N	f	\N
302	2025-09-04	Sotreq - Parauapebas	Mateus da S. Araújo	PEM4D23	Willian W. V. Oliveira	Madeira	14790	13190	\N	\N	t	\N
327	2025-09-10	KGR - Pátio 2	\N	NSZ4472	Willian W. V. Oliveira	Misto	11350	9870	\N	10122	t	\N
328	2025-09-09	KGR - Pátio 2	Evando M. Silva	RWT4E53	Willian W. V. Oliveira	Madeira	32340	13050	\N	\N	f	\N
322	2025-09-09	Vale - Mina de Carajás	Jean M. Pinho	PRZ3D34	Willian W. V. Oliveira	Orgânico	22950	13540	\N	\N	t	\N
287	2025-09-01	Sotreq - Parauapebas	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Madeira	14940	13090	\N	10066	t	\N
338	2025-09-11	Esco	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Madeira	9960	9650	\N	10129	t	\N
339	2025-09-12	Traterra	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Misto	9920	9520	\N	10131	t	\N
340	2025-09-12	Traterra	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Papelão	10110	9970	\N	10131	t	\N
1261	2026-04-13	FLSmidth	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13490	13040	\N	2494	t	\N
288	2025-09-01	Litucera	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Misto	19190	13450	\N	\N	f	CR913
1286	2026-04-17	Geominas	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	7880	6970	\N	2577	t	\N
286	2025-09-01	Correias Mercúrio	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Cavaco	48620	22250	\N	\N	f	\N
735	2025-12-16	Virtu GNL - Parauapebas	Luciano da S. Menedes	MWI4I17	Willian W. V. Oliveira	Plástico	5190	5120	\N	1077	t	\N
736	2025-12-16	Virtu GNL - Parauapebas	Luciano da S. Menedes	MWI4I17	Willian W. V. Oliveira	Misto	5120	5070	\N	1077	t	\N
299	2025-09-04	Cerâmica Carajás	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Cavaco	45430	21060	\N	\N	f	\N
293	2025-09-03	Corex - Antas Norte	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	Misto	13660	13330	\N	10063	t	\N
330	2025-09-10	Vale - S11D	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Orgânico	22700	12890	\N	\N	t	CR937
1217	2026-04-07	Prefeitura de Curionópolis	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Composto Orgânico	30020	13620	\N	\N	f	Doação
294	2025-09-03	Corex - Antas Norte	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	Misto	12780	12270	\N	10063	t	\N
331	2025-09-10	Corex - Antas Norte	Rui M. F. Castro	RWW7D96	Willian W. V. Oliveira	Misto	13530	13120	\N	10121	t	\N
1174	2026-03-31	Vale - Mina de Carajás	Francinaldo L. da Silva	PTJ6212	Willian W. V. Oliveira	Papel e Papelão	21150	17550	\N	\N	t	\N
347	2025-09-12	Sotreq - Canaã	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto	7830	7730	\N	10130	t	\N
348	2025-09-12	Sotreq - Canaã	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Papelão	7730	6760	\N	10130	t	\N
349	2025-09-12	Sotreq - Canaã	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Plástico	6760	6660	\N	10130	t	\N
350	2025-09-15	KGR - Pátio 2	Evando M. Silva	RWT4E53	Willian W. V. Oliveira	Madeira	30420	12980	\N	\N	t	\N
351	2025-09-15	KGR - Pátio 2	Evando M. Silva	RWT4E53	Willian W. V. Oliveira	Madeira	30480	12980	\N	\N	t	\N
353	2025-09-15	Friboi Frigorifico JBS	Evando M. Silva	RWT4E53	Willian W. V. Oliveira	Cavaco	46090	21190	\N	\N	f	\N
354	2025-09-15	CCBN	\N	MWI4I17	Willian W. V. Oliveira	Misto	5740	5020	\N	10155	t	\N
372	2025-09-19	C.A.W.	Luciano da S. Menedes	SZJ0E10	Willian W. V. Oliveira	RCC	14810	12150	\N	10165	t	\N
360	2025-09-17	Cerâmica Carajás	Evando M. Silva	RWW7D96	Willian W. V. Oliveira	Cavaco	46070	21190	\N	\N	f	\N
376	2025-09-19	Sapatinho de Luxo	Luciano da S. Menedes	MWI4I17	Willian W. V. Oliveira	Misto	5400	5040	\N	10171	t	\N
367	2025-09-18	Vale - Salobo	Zaqueu P. Conceição	QQZ7F05	Willian W. V. Oliveira	Plástico	21650	19910	\N	\N	t	Big Bag
371	2025-09-19	Vale - Salobo	Zaqueu P. Conceição	QQZ7F05	Willian W. V. Oliveira	Plástico	21310	19770	\N	\N	t	\N
1218	2026-04-07	Prefeitura de Curionópolis	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Composto Orgânico	28070	13620	\N	\N	f	Doação
374	2025-09-19	KGR - Pátio 2	\N	QVW5F45	Willian W. V. Oliveira	Madeira	31020	13150	\N	\N	t	\N
377	2025-09-22	Friboi Frigorifico JBS	Jean M. Pinho	PRZ3D34	Willian W. V. Oliveira	Cavaco	47630	21350	\N	\N	f	\N
379	2025-09-23	Epiroc	Rui M. F. Castro	SZJ0E10	Willian W. V. Oliveira	Papelão	12980	12790	\N	10170	t	\N
380	2025-09-23	Epiroc	Rui M. F. Castro	SZJ0E10	Willian W. V. Oliveira	Plástico	12130	12074	\N	\N	t	\N
385	2025-09-23	KGR - Pátio 2	\N	QVW5F45	Willian W. V. Oliveira	Madeira	26460	13150	\N	\N	t	\N
386	2025-09-23	KGR - Pátio 2	\N	QVW5F45	Willian W. V. Oliveira	Madeira	25940	13150	\N	\N	t	\N
387	2025-09-23	Geosol	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto de CSAO	10070	7270	\N	10189	t	\N
389	2025-09-23	Vale - Mina de Carajás	Jean M. Pinho	PRZ3D34	Willian W. V. Oliveira	Orgânico	23290	13540	\N	\N	t	\N
375	2025-09-19	KGR - Pátio 2	\N	QVW5F45	Willian W. V. Oliveira	Madeira	26260	13150	\N	\N	t	\N
1196	2026-04-02	Vale - Serra Leste	Olimpio F. de Oliveira	RSF0G51	Willian W. V. Oliveira	Papelão	17520	15480	\N	\N	t	\N
378	2025-09-22	Truck Service	Luciano da S. Menedes	MWI4I17	Willian W. V. Oliveira	Misto	5070	4900	\N	10173	t	\N
398	2025-09-24	Geosol	Leandro A. Araújo	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	7860	5410	\N	10196	t	\N
399	2025-09-25	Vale - S11D	Jean M. Pinho	PRZ3D34	Willian W. V. Oliveira	Orgânico	24470	13540	\N	\N	t	\N
401	2025-09-25	KGR - Pátio 2	\N	QVW5F45	Willian W. V. Oliveira	Madeira	26370	13150	\N	\N	t	\N
343	2025-09-12	Plangecon	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Misto	13380	13150	\N	10138	t	\N
388	2025-09-23	Corex - Antas Norte	Rui M. F. Castro	RWW7D96	Willian W. V. Oliveira	Misto	13800	13160	\N	10177	t	\N
344	2025-09-12	Plangecon	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Papelão	12720	12660	\N	10138	t	\N
392	2025-09-24	Litucera	Mateus da S. Araújo	RWT4E53	Willian W. V. Oliveira	Misto	23580	13340	\N	\N	f	CR913
394	2025-09-24	Sotreq - Parauapebas	Mateus da S. Araújo	RWT4E53	Willian W. V. Oliveira	Madeira	15350	12970	\N	10197	t	CR924
355	2025-09-15	VIX Ambiental	Mateus da S. Araújo	RWZ9B70	Willian W. V. Oliveira	Misto de Perigosos	25860	12890	\N	\N	f	CR921
345	2025-09-12	Plangecon	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Plástico	12290	12140	\N	10138	t	\N
346	2025-09-12	Traterra	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Sucata Metálica Ferrosa	12570	9840	\N	10131	t	\N
352	2025-09-15	Canopus Veículos	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Misto	9770	9470	\N	10098	t	\N
404	2025-09-25	Armac	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto	6980	6770	\N	10200	t	\N
406	2025-09-25	Vale - Mina de Carajás	Jean M. Pinho	PRZ3D34	Willian W. V. Oliveira	Orgânico	22960	13150	\N	\N	t	\N
410	2025-09-26	Friboi Frigorifico JBS	Jean M. Pinho	QVW5F45	Willian W. V. Oliveira	Cavaco	48870	21190	\N	\N	f	\N
411	2025-09-26	Tasa Lubrificantes	Felipe Sousa	ETV6H81	Willian W. V. Oliveira	Óleo	12800	11640	\N	\N	f	\N
1197	2026-04-02	Corex - Pedra Branca	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	9330	7490	\N	2357	t	\N
1219	2026-04-07	Corex - Pedra Branca	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Misto	17950	13520	\N	\N	t	\N
432	2025-10-03	Vale - S11D	Jean M. Pinho	PRZ3D34	Willian W. V. Oliveira	Orgânico	35510	21350	\N	\N	t	\N
438	2025-10-07	Friboi Frigorifico JBS	Jean M. Pinho	PRZ3D34	Willian W. V. Oliveira	Cavaco	46420	21350	\N	\N	f	\N
409	2025-09-26	Aena	Luciano da S. Menedes	MWI4I17	Willian W. V. Oliveira	Misto	5500	5050	\N	10198	t	\N
1262	2026-04-13	FLSmidth	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Madeira	13370	12880	\N	2494	t	\N
1287	2026-04-17	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	21090	19720	\N	\N	t	\N
1175	2026-03-31	Vale - Mina de Carajás	Cristiano dos R. Silva	UJM9G12	Willian W. V. Oliveira	Papel e Papelão	16220	13560	\N	\N	t	\N
431	2025-10-03	Corex - Antas Norte	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de CSAO	9910	6860	\N	10239	t	\N
425	2025-10-02	Intertek	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Pó de Amostra	15120	12370	\N	10237	t	\N
445	2025-10-08	Sotreq - Canaã	Jonathas S. Nunes	SCA9I45	Willian W. V. Oliveira	Papelão	8780	8100	\N	\N	t	\N
449	2025-10-08	Sotreq - Canaã	Jonathas S. Nunes	SCA9I45	Willian W. V. Oliveira	Papelão	8780	8100	\N	10270	t	\N
1337	2026-07-16	Plangecon	Eduardo dos S. Campos	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	6050	5010	\N	3536	t	\N
1321	2026-04-23	Armac	Andnilson da S. Sarafim	NSZ4472	Willian W. V. Oliveira	Misto de Perigosos	11630	10890	\N	2613	t	\N
1306	2026-04-22	Plangecon	Andnilson da S. Sarafim	NSZ4472	Willian W. V. Oliveira	Misto de Perigosos	10200	10010	\N	2603	t	\N
428	2025-10-02	Litucera	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Misto	22600	12970	\N	\N	f	CR911
429	2025-10-03	Energisa	Luciano da S. Menedes	MWI4I17	Willian W. V. Oliveira	Madeira	5190	5070	\N	10216	t	\N
737	2025-12-16	Virtu GNL - Parauapebas	Luciano da S. Menedes	MWI4I17	Willian W. V. Oliveira	Orgânico	5070	4960	\N	1077	t	\N
407	2025-09-26	Frigol	Mateus da S. Araújo	QVW5F45	Willian W. V. Oliveira	Plástico	16330	13810	\N	\N	t	\N
417	2025-09-30	Partage Shopping	Mateus da S. Araújo	PEM4D23	Willian W. V. Oliveira	Papelão	14680	11660	\N	10223	t	\N
1241	2026-04-10	VIX Ambiental	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Misto de Perigosos	27070	13620	\N	\N	f	CR921
454	2025-10-09	Sotreq - Parauapebas	Rivaldo A. de Sousa	RWT4E53	Willian W. V. Oliveira	Madeira	15580	13190	\N	10275	t	\N
408	2025-09-26	Traterra	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Misto	10030	9480	\N	10204	t	\N
412	2025-09-29	Intertek	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Pó de Amostra	15030	9480	\N	10210	t	\N
413	2025-09-29	Esco	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Madeira	11070	10070	\N	10213	t	\N
416	2025-09-30	Condomínio Nova Vida	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Misto	10260	9480	\N	10206	t	\N
451	2025-10-08	Corex - Antas Norte	Rui M. F. Castro	RWW7D96	Willian W. V. Oliveira	Misto	13860	13220	\N	10263	t	\N
414	2025-09-30	Corex - Antas Norte	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Plástico	12600	12500	\N	10211	t	\N
415	2025-09-30	Corex - Antas Norte	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Sucata Eletrônica	13440	12500	\N	10211	t	\N
8	2025-06-12	Geosol	Rui M. F. Castro	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5760	4970	\N	9672	t	\N
96	2025-07-10	Geosol	Rui M. F. Castro	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5570	5040	\N	9813	t	\N
38	2025-06-25	Plangecon	Rui M. F. Castro	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5620	5200	\N	9736	t	\N
102	2025-07-11	Esco	Júlio R. S. Morais	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	9320	6650	\N	9820	t	\N
108	2025-07-14	Armac	Rui M. F. Castro	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	6300	5210	\N	9828	t	\N
121	2025-07-18	Ômega Service	Rui M. F. Castro	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5910	4940	\N	9839	t	\N
93	2025-07-09	Sandvik	Júlio R. S. Morais	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	8540	6610	\N	9806	t	\N
171	2025-07-31	Geosol	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	6880	6770	\N	9912	t	\N
177	2025-07-31	Link's Manutenções de Equipamentos	Rui M. F. Castro	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	6060	5790	\N	9914	t	\N
178	2025-07-31	FLSmidth	Rui M. F. Castro	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5790	5100	\N	9917	t	\N
176	2025-07-31	VS-10	Rui M. F. Castro	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	6350	6060	\N	9911	t	\N
182	2025-08-04	Sandvik	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	7750	6970	\N	9925	t	\N
194	2025-08-07	Traterra	Mauricio A. Souza	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	6000	5270	\N	9948	t	16xTambor
197	2025-08-08	Intertek	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	Misto de Perigosos	17610	12480	\N	9951	t	\N
199	2025-08-11	VIX Ambiental	Evando M. Silva	PRZ3D34	Willian W. V. Oliveira	Misto de Perigosos	28420	13830	\N	\N	f	CR921
224	2025-08-18	FLSmidth	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	7930	6840	\N	9988	t	\N
227	2025-08-19	Armac	Mauricio A. Souza	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5880	5240	\N	9992	t	\N
237	2025-08-20	Ômega Service	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	8740	6870	\N	9996	t	\N
246	2025-08-21	Geosol	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	7990	7060	\N	10010	t	\N
271	2025-08-27	VIX Ambiental	Iranilson C. Aroucha	PRZ3D34	Willian W. V. Oliveira	Misto de Perigosos	26090	13200	\N	\N	f	CR920
289	2025-09-01	Sandvik	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	8370	7050	\N	10068	t	\N
295	2025-09-03	Hidral Press	Rui M. F. Castro	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5230	4980	\N	10079	t	\N
309	2025-09-05	Traterra	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	7210	6890	\N	10094	t	\N
312	2025-09-04	Armac	Rui M. F. Castro	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	6090	5670	\N	10086	t	\N
324	2025-09-10	FLSmidth	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	8050	6790	\N	10120	t	\N
332	2025-09-11	Traterra	Rui M. F. Castro	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5480	5170	\N	10124	t	\N
337	2025-09-11	Geosol	Rui M. F. Castro	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5930	5530	\N	10127	t	\N
403	2025-09-25	Armac	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	7690	6980	\N	10200	t	\N
441	2025-10-07	Tecnoloc	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	7340	6940	\N	10262	t	\N
463	2025-10-14	VIX Ambiental	Jean M. Pinho	PRZ3D34	Willian W. V. Oliveira	Misto de Perigosos	28910	13540	\N	\N	f	CR920
465	2025-10-14	Geosol	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	7600	7470	\N	10296	t	\N
466	2025-10-14	Geosol	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	7470	6570	\N	10296	t	\N
1266	2026-04-15	Vale - Mina de Carajás	Thiago N. de Araujo	PYO0C47	Willian W. V. Oliveira	Plástico	16460	13830	\N	\N	t	\N
1176	2026-03-31	IPC	Antonio A. S. Alberto	OON4D23	Willian W. V. Oliveira	Plástico	26410	18690	\N	\N	f	\N
1198	2026-04-02	Vale - Mina de Carajás	Elenilson L. Santos	UJM9G12	Willian W. V. Oliveira	Plástico	15110	13400	\N	\N	t	\N
381	2025-09-23	Plangecon	Luciano da S. Menedes	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	6090	5370	\N	10184	t	\N
405	2025-09-25	Traterra	Luciano da S. Menedes	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5400	4920	\N	10202	t	\N
1242	2026-04-10	Litucera	\N	JBH0E45	Willian W. V. Oliveira	Misto	27600	13510	\N	\N	f	CR931
474	2025-10-17	ISL Rio Verde	Wanderson G. M. de Souza	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	5630	5170	\N	10312	t	\N
475	2025-10-17	Partage Shopping	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Papelão	14380	11650	\N	10316	t	\N
1212	2026-04-06	Intertek	Andnilson da S. Sarafim	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5920	5060	\N	2382	t	\N
426	2025-10-02	Sandvik	Luciano da S. Menedes	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	6650	5370	\N	10260	t	\N
265	2025-08-27	Geosol	Mateus da S. Araújo	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	8330	7960	\N	10043	t	\N
393	2025-09-24	VIX Ambiental	Mateus da S. Araújo	PEM4D23	Willian W. V. Oliveira	Misto de Perigosos	24300	13190	\N	\N	f	CR919
18	2025-06-17	VIX Ambiental	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Misto de Perigosos	27100	13480	\N	\N	f	CR921
192	2025-08-07	VIX Ambiental	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Misto de Perigosos	27720	13450	\N	\N	f	CR 920
467	2025-10-16	Friboi Frigorifico JBS	Rivaldo A. de Sousa	RWT4E53	Willian W. V. Oliveira	Cavaco	45090	21190	\N	\N	f	\N
147	2025-07-28	Corex - Pedra Branca	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	11340	6770	\N	9888	t	\N
296	2025-09-03	Corex - Pedra Branca	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	9550	7260	\N	10080	t	\N
397	2025-09-24	Corex - Pedra Branca	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	9870	7250	\N	10190	t	\N
59	2025-07-01	Corex - Antas Norte	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	9140	6770	\N	9762	t	\N
170	2025-07-31	Corex - Antas Norte	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	9290	7300	\N	9898	t	\N
430	2025-10-03	Corex - Antas Norte	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	10360	9910	\N	10239	t	\N
1177	2026-03-31	Sandvik	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Madeira	9080	8610	\N	2329	t	\N
1243	2026-04-10	Litucera	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Misto	19590	13510	\N	\N	f	CR905
1308	2026-04-22	Corex - Pedra Branca	Andnilson da S. Sarafim	NSZ4472	Willian W. V. Oliveira	Sucata de Cobre	10720	10050	\N	\N	t	\N
1267	2026-04-15	Friboi Frigorifico JBS	Wendol L. B. Santos	RWT4E53	Willian W. V. Oliveira	Cavaco	48400	21190	\N	\N	f	\N
1199	2026-04-02	Vale - Mina de Carajás	Francinaldo L. da Silva	PTJ6212	Willian W. V. Oliveira	Plástico	20080	17470	\N	\N	t	\N
1221	2026-04-07	Corex - Antas Norte	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13410	\N	\N	2411	t	\N
505	2025-10-28	Vale - Mina de Carajás	Cristiano dos R. Silva	PTJ2973	Willian W. V. Oliveira	Papelão	18750	16790	\N	\N	t	\N
516	2025-10-29	Vale - Mina de Carajás	Cristiano dos R. Silva	PTJ2973	Willian W. V. Oliveira	Plástico Maleável	19940	17490	\N	\N	t	\N
529	2025-11-03	Vale - Mina de Carajás	Cristiano dos R. Silva	PTJ2973	Willian W. V. Oliveira	Plástico Rígido	19870	17690	\N	\N	t	\N
504	2025-10-27	Geosol	Rui M. F. Castro	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5640	5210	\N	10363	t	\N
1216	2026-04-07	Aena	Andnilson da S. Sarafim	MWI4I17	Willian W. V. Oliveira	Misto	5650	5060	\N	2410	t	\N
1285	2026-04-17	Canopus Veículos	Andnilson da S. Sarafim	NSZ4472	Willian W. V. Oliveira	Misto	10380	9920	\N	2567	t	\N
509	2025-10-28	Litucera	\N	RWT4E53	Willian W. V. Oliveira	Misto	28580	13190	\N	\N	f	CR913
510	2025-10-29	IPC	Hygo	MPY9F29	Willian W. V. Oliveira	Fardo de Plástico(PEAD)	11090	8310	\N	\N	f	\N
1288	2026-04-17	Epiroc	Andnilson da S. Sarafim	NSZ4472	Willian W. V. Oliveira	Papelão	9700	9540	\N	2569	t	\N
1322	2026-04-23	Armac	Andnilson da S. Sarafim	NSZ4472	Willian W. V. Oliveira	Plástico	10890	9910	\N	2613	t	\N
1289	2026-04-17	Cerâmica Carajás	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Cavaco	46090	21510	\N	\N	f	\N
497	2025-10-24	Sotreq - Parauapebas	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Madeira	15120	13000	\N	10356	t	\N
527	2025-11-03	Corex - Antas Norte	Luciano da S. Menedes	RWW7D96	Willian W. V. Oliveira	Misto	13960	13220	\N	10388	t	\N
523	2025-10-31	Litucera	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Misto	28280	13640	\N	\N	f	CR911
524	2025-10-31	Partage Shopping	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Papelão	14290	11640	\N	\N	t	\N
503	2025-10-27	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico Maleável	22070	20190	\N	\N	t	\N
514	2025-10-29	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Papelão	22490	19980	\N	\N	t	\N
535	2025-11-04	Vale - Serra Leste	Francinaldo L. da Silva	NWC5376	Willian W. V. Oliveira	Papelão	16930	14810	\N	\N	t	+Plástico Rígido
526	2025-10-31	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico Maleável	21350	19800	\N	\N	t	\N
481	2025-10-20	Sotreq - Parauapebas	Wanderson G. M. de Souza	MWI4I17	Willian W. V. Oliveira	Pneu	6970	5980	\N	10322	t	\N
530	2025-11-03	Geosol	Rui M. F. Castro	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	6070	5340	\N	10400	t	\N
525	2025-10-31	Sotreq - Parauapebas	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Madeira	15370	13000	\N	\N	t	\N
480	2025-10-20	Sotreq - Parauapebas	Luciano da S. Menedes	QVW5F45	Willian W. V. Oliveira	Madeira	15890	13920	\N	10332	t	\N
483	2025-10-21	Friboi Frigorifico JBS	Luciano da S. Menedes	QVW5F45	Willian W. V. Oliveira	Cavaco	45560	21190	\N	\N	f	\N
487	2025-10-22	VIX Ambiental	Luciano da S. Menedes	PEM4D23	Willian W. V. Oliveira	Misto de Perigosos	24900	13230	\N	\N	f	CR921
528	2025-11-03	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Papelão	22140	20040	\N	\N	t	+Papel
1264	2026-04-15	Alterosa Pneus	Luciano da S. Menedes	PRZ3D34	Willian W. V. Oliveira	Madeira	25460	13790	\N	\N	f	\N
536	2025-11-04	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Big Bag	22430	20290	\N	\N	t	+Plástico Maleável
596	2025-11-17	Vale - Salobo	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto	7110	6740	\N	\N	t	Arara Azul
498	2025-10-24	Cerâmica Carajás	Luciano da S. Menedes	PRZ3D34	Willian W. V. Oliveira	Cavaco	43590	21350	\N	\N	f	\N
507	2025-10-28	Cerâmica Carajás	Luciano da S. Menedes	QVW5F45	Willian W. V. Oliveira	Cavaco	42030	21190	\N	\N	f	\N
518	2025-10-30	Friboi Frigorifico JBS	Luciano da S. Menedes	QVW5F45	Willian W. V. Oliveira	Cavaco	42330	21190	\N	\N	f	\N
531	2025-11-03	Litucera	Luciano da S. Menedes	RWT4E53	Willian W. V. Oliveira	Misto	23750	14070	\N	\N	f	CR921
738	2025-12-16	Virtu GNL - Parauapebas	Luciano da S. Menedes	MWI4I17	Willian W. V. Oliveira	Sucata Metálica Ferrosa	4960	\N	\N	1077	t	\N
747	2025-12-15	Sotreq - Canaã	Luciano da S. Menedes	MWI4I17	Willian W. V. Oliveira	Misto	5920	5070	\N	1062	t	\N
484	2025-10-21	Geosol	Wanderson G. M. de Souza	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	6260	4980	\N	10336	t	\N
492	2025-10-22	FLSmidth	Wanderson G. M. de Souza	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	6090	5080	\N	10345	t	\N
500	2025-10-27	Aena	Wanderson G. M. de Souza	MWI4I17	Willian W. V. Oliveira	Misto	5660	5040	\N	10348	t	\N
515	2025-10-29	KGR - Pátio 2	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Misto	10970	9730	\N	10379	t	\N
517	2025-10-29	KGR - Pátio 2	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Sucata Metálica Ferrosa	14030	10070	\N	\N	t	\N
520	2025-10-30	Geosol	Wanderson G. M. de Souza	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	7770	4940	\N	10382	t	\N
538	2025-11-04	Virtu GNL - Parauapebas	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Madeira	6880	6720	\N	10411	t	\N
540	2025-11-05	Vale - Mina de Carajás	Wilson C. Amorim	RSF0G21	Willian W. V. Oliveira	Plástico Rígido	19210	17020	\N	\N	t	\N
1178	2026-03-31	Sandvik	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	8610	7160	\N	2329	t	\N
543	2025-11-05	Vale - Mina de Carajás	Wilson C. Amorim	RSF0G21	Willian W. V. Oliveira	Papelão	20190	17130	\N	\N	t	+Papel
1200	2026-04-02	Canopus Veículos	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	12440	12190	\N	2372	t	\N
550	2025-11-07	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico Rígido	21890	20160	\N	\N	t	\N
551	2025-11-07	Vale - Mina de Carajás	Wilson C. Amorim	RSF0G21	Willian W. V. Oliveira	Plástico Rígido	19070	17080	\N	\N	t	\N
552	2025-11-07	Vale - Mina de Carajás	Wilson C. Amorim	PTJ2973	Willian W. V. Oliveira	Plástico Rígido	19430	17470	\N	\N	t	\N
547	2025-11-07	Litucera	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Misto	23130	13640	\N	\N	f	CR911
555	2025-11-10	Vale - Mina de Carajás	Wilson C. Amorim	RSF0G21	Willian W. V. Oliveira	Plástico Rígido	18690	16850	\N	\N	t	\N
557	2025-11-10	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Papelão	21830	20160	\N	\N	t	+Papel
558	2025-11-10	Leopel	Emilio Gempka	ATR2722	Willian W. V. Oliveira	Papelão	37550	16970	\N	\N	f	Fardos-22P-30G
1265	2026-04-15	IPC	Ruan	PSC8H77	Willian W. V. Oliveira	Plástico	26690	16960	\N	\N	f	Plático pré triturado
566	2025-11-11	Corex - Antas Norte	Rui M. F. Castro	RWW7D96	Willian W. V. Oliveira	Misto	13790	13190	\N	10434	t	\N
563	2025-11-11	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Papelão	22100	20170	\N	\N	t	+Papel
571	2025-11-13	Vale - Mina de Carajás	Olimpio F. de Oliveira	RSF0G51	Willian W. V. Oliveira	Plástico Rígido	17430	15900	\N	\N	t	\N
585	2025-11-14	Vale - Mina de Carajás	Olimpio F. de Oliveira	RSF0G51	Willian W. V. Oliveira	Plástico Rígido	27380	23520	\N	\N	t	\N
546	2025-11-06	Friboi Frigorifico JBS	Rivaldo A. de Sousa	PRZ3D34	Willian W. V. Oliveira	Cavaco	46470	21350	\N	\N	f	\N
573	2025-11-13	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico Rígido	22190	20170	\N	\N	t	\N
574	2025-11-13	IPC	Severino I. B. Santos	DPC8B40	Willian W. V. Oliveira	Plástico Maleável	22910	17800	\N	\N	f	\N
582	2025-11-14	Friboi Frigorifico JBS	\N	RWT4E53	Willian W. V. Oliveira	Cavaco	43970	21190	\N	\N	f	\N
1290	2026-04-20	Agropecuária Oliveira	Jone	SFP8G55	Willian W. V. Oliveira	\N	45590	16280	\N	\N	f	Pesagem para terceiro / R$ 50 pagos em espécie na entrada
583	2025-11-14	IPC	Cleiton O. Silva	OLY4G60	Willian W. V. Oliveira	Fardo de Plástico(PS)	25520	23630	\N	\N	f	\N
584	2025-11-14	IPC	Cleiton O. Silva	OLY4G60	Willian W. V. Oliveira	Fardo de Plástico(Pet)	26250	25520	\N	\N	f	\N
548	2025-11-07	Friboi Frigorifico JBS	Rivaldo A. de Sousa	PRZ3D34	Willian W. V. Oliveira	Madeira	42950	21350	\N	\N	t	Toras de Eucalipto
1309	2026-04-22	IPC	Natanael	HWY4B60	Willian W. V. Oliveira	Plástico	8210	7180	\N	\N	f	PP preto 5 fardos
580	2025-11-13	Corex - Antas Norte	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de CSAO	12610	7890	\N	10449	t	\N
561	2025-11-11	Sotreq - Parauapebas	Rivaldo A. de Sousa	PRZ3D34	Willian W. V. Oliveira	Madeira	16310	13540	\N	10439	t	\N
589	2025-11-14	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico Rígido	21580	20010	\N	\N	t	\N
1323	2026-04-23	Sotreq - Canaã	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Plástico	8280	8170	\N	2614	t	\N
586	2025-11-14	Vale - Mina de Carajás	Thiago N. de Araujo	PYO0C47	Willian W. V. Oliveira	Big Bag	25460	21670	\N	\N	t	+Plástico Maleável & Plástico Rígido
1268	2026-04-15	Plangecon	Andnilson da S. Sarafim	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	6110	5060	\N	2524	t	\N
581	2025-11-13	Corex - Antas Norte	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	7890	6720	\N	10449	t	\N
984	2026-02-13	Vale - Mina de Carajás	Antonio W da. Conceição	PTJ4957	Willian W. V. Oliveira	Plástico	20730	18660	\N	\N	t	\N
539	2025-11-05	Vale - Mina de Carajás	Cristiano dos R. Silva	PTJ2973	Willian W. V. Oliveira	Plástico Rígido	19420	17490	\N	\N	t	\N
542	2025-11-05	Vale - Mina de Carajás	Cristiano dos R. Silva	PTJ2973	Willian W. V. Oliveira	Papelão	21000	17700	\N	\N	t	+Papel
570	2025-11-13	Vale - Mina de Carajás	Francinaldo L. da Silva	NWC5376	Willian W. V. Oliveira	Plástico Rígido	17120	15000	\N	\N	t	\N
556	2025-11-10	Friboi Frigorifico JBS	Luciano da S. Menedes	RWZ9B70	Willian W. V. Oliveira	Cavaco	44190	22250	\N	\N	f	\N
1244	2026-04-10	Correias Mercúrio	Luciano da S. Menedes	RWT4E53	Willian W. V. Oliveira	Cavaco	46840	21190	\N	\N	f	\N
565	2025-11-12	Prefeitura de Parauapebas	Luciano da S. Menedes	PEM4D23	Willian W. V. Oliveira	Misto	17620	3580	\N	\N	f	CR902
568	2025-11-12	VIX Ambiental	Luciano da S. Menedes	PEM4D23	Willian W. V. Oliveira	Misto de Perigosos	26360	13630	\N	\N	f	CR919
572	2025-11-13	Vale - S11D	Luciano da S. Menedes	PEM4D23	Willian W. V. Oliveira	Misto	19020	13500	\N	\N	t	CR901
576	2025-11-13	Partage Shopping	Luciano da S. Menedes	PEM4D23	Willian W. V. Oliveira	Papelão	14270	11630	\N	10452	t	\N
588	2025-11-14	Hidral Press	Luciano da S. Menedes	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5480	5050	\N	10454	t	\N
626	2025-11-21	Geominas	Mateus da S. Araújo	RWW7D96	Willian W. V. Oliveira	Misto	13400	13040	\N	10482	t	\N
603	2025-11-17	Link's Manutenções de Equipamentos	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	7900	7660	\N	10468	t	\N
604	2025-11-17	Tecnoloc	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	7660	7060	\N	10465	t	\N
1201	2026-04-02	Esco	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Madeira	12620	12190	\N	2374	t	\N
1179	2026-03-31	Condomínio Nova Vida	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13480	12300	\N	2279	t	\N
637	2025-11-24	Tasa Lubrificantes	Ricardo L. Silva	JUQ7J53	Willian W. V. Oliveira	Óleo	9420	8010	\N	\N	f	\N
606	2025-11-18	Leopel	Fabricio S. Lima	NVT6G81	Willian W. V. Oliveira	Papelão	30850	14230	\N	\N	f	\N
1245	2026-04-13	Geominas	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13030	12570	\N	2487	t	\N
612	2025-11-18	Taipy Construções	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto	10510	10450	\N	10476	t	\N
613	2025-11-18	Geosol	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de CSAO	10450	7330	\N	10477	t	\N
614	2025-11-18	Armac	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	7330	6980	\N	10475	t	\N
615	2025-11-18	Armac	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto	6980	6710	\N	10475	t	\N
618	2025-11-19	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico Rígido	21970	19790	\N	\N	t	\N
622	2025-11-21	Vale - S11D	\N	\N	Willian W. V. Oliveira	Misto	5380	5260	\N	\N	t	Recicláveis
623	2025-11-21	Vale - S11D	\N	\N	Willian W. V. Oliveira	Misto	5410	5260	\N	\N	t	Recicláveis
625	2025-11-21	Alterosa Pneus	Jean M. Pinho	QVW5F45	Willian W. V. Oliveira	Cavaco	40400	21190	\N	\N	f	\N
627	2025-11-21	Vale - S11D	\N	\N	Willian W. V. Oliveira	Misto	5430	5260	\N	\N	t	Recicláveis
628	2025-11-21	Vale - S11D	\N	\N	Willian W. V. Oliveira	Misto	5490	5260	\N	\N	t	Recicláveis
629	2025-11-21	Vale - S11D	\N	\N	Willian W. V. Oliveira	Misto	5620	5260	\N	\N	t	Recicláveis
630	2025-11-21	Vale - S11D	\N	\N	Willian W. V. Oliveira	Misto	5350	5260	\N	\N	t	Recicláveis
619	2025-11-21	Corex - Pedra Branca	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	8840	6730	\N	10478	t	\N
631	2025-11-21	Geosol	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	7790	6980	\N	10485	t	\N
1291	2026-04-20	Cerâmica Carajás	Erilson A. Lima	OTV3J14	Willian W. V. Oliveira	Cavaco	57330	27460	\N	\N	f	\N
634	2025-11-24	Prefeitura de Parauapebas	\N	RWT4E53	Willian W. V. Oliveira	Misto	26310	14310	\N	\N	f	CR902
621	2025-11-21	Geominas	Mateus da S. Araújo	RWW7D96	Willian W. V. Oliveira	Madeira	13730	13400	\N	10482	t	\N
605	2025-11-17	Esco	Jonathas S. Nunes	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	5680	5080	\N	10466	t	\N
645	2025-11-25	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico Rígido	21980	20270	\N	\N	t	\N
646	2025-11-25	Vale - Mina de Carajás	Wilson C. Amorim	RSF0G21	Willian W. V. Oliveira	Plástico Rígido	23710	21510	\N	\N	t	\N
597	2025-11-17	Litucera	Luciano da S. Menedes	PEM4D23	Willian W. V. Oliveira	Misto	27630	13720	\N	\N	f	CR913
653	2025-11-27	Vale - Mina de Carajás	\N	NWD7433	Willian W. V. Oliveira	Papelão	17230	15270	\N	\N	t	+Papel
655	2025-11-27	Armac	Rui M. F. Castro	MWI4I17	Willian W. V. Oliveira	Misto	5610	5410	\N	10517	t	\N
657	2025-11-27	Armac	Rui M. F. Castro	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5410	5160	\N	10517	t	\N
607	2025-11-18	Plangecon	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Plástico	12370	12280	\N	10471	t	\N
1324	2026-04-23	Sotreq - Canaã	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto	8170	7860	\N	2614	t	\N
652	2025-11-27	Vale - Serra Leste	Francinaldo L. da Silva	NWC5376	Willian W. V. Oliveira	Papelão	26210	22450	\N	\N	t	+Plástico Rígido
650	2025-11-27	Sotreq - Parauapebas	Mateus da S. Araújo	PRZ3D34	Willian W. V. Oliveira	Madeira	15820	13750	\N	10516	t	\N
654	2025-11-27	Partage Shopping	Mateus da S. Araújo	PRZ3D34	Willian W. V. Oliveira	Papelão	14630	11910	\N	10515	t	\N
1223	2026-04-08	Votorantim	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Cavaco	45870	21360	\N	\N	f	\N
620	2025-11-21	Litucera	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Misto	22460	13720	\N	\N	f	CR911
644	2025-11-26	VIX Ambiental	Rafael da S. Bezerra	PRZ3D34	Willian W. V. Oliveira	Misto de Perigosos	29180	13860	\N	\N	f	CR920
640	2025-11-25	Vale - Mina de Carajás	Thiago N. de Araujo	PTJ6212	Willian W. V. Oliveira	Plástico Rígido	19250	17260	\N	\N	t	\N
647	2025-11-25	Vale - Mina de Carajás	Thiago N. de Araujo	PTJ6212	Willian W. V. Oliveira	Plástico Maleável	19370	17380	\N	\N	t	\N
617	2025-11-19	Corex - Pedra Branca	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Misto	18290	13910	\N	10479	t	\N
1395	2026-07-28	Leopel	João M. F. Fernandes	IYX1H98	Willian W. V. Oliveira	Papelão	36730	18310	\N	\N	f	\N
658	2025-11-27	Hidral Press	Rui M. F. Castro	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5160	4890	\N	10511	t	\N
660	2025-11-27	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico Rígido	21720	20000	\N	\N	t	\N
661	2025-11-27	Ômega Service	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	9190	8480	\N	10519	t	\N
662	2025-11-27	VForte	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	8480	8350	\N	10518	t	\N
663	2025-11-27	FLSmidth	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	8350	6750	\N	10510	t	\N
1180	2026-03-31	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	26310	19450	\N	\N	t	\N
664	2025-11-28	IPC	Edson S. Moura	ABT5F88	Willian W. V. Oliveira	Plástico	21250	17790	\N	\N	f	Plástico Misto
666	2025-11-28	IPC	Edson S. Moura	ABT5F88	Willian W. V. Oliveira	Plástico	23780	21250	\N	\N	f	Plástico Branco
1224	2026-04-08	KGR - Pátio 2	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	15580	12870	\N	2441	t	\N
669	2025-12-01	Vale - Mina de Carajás	Emerson L. Simões	RSF0G21	Willian W. V. Oliveira	Papel e Papelão	23700	21450	\N	\N	t	\N
670	2025-12-01	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico Rígido	21330	19840	\N	\N	t	\N
672	2025-12-01	Geosol	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de CSAO	7720	6590	\N	\N	t	\N
674	2025-12-02	Vale - Mina de Carajás	Emerson L. Simões	RSF0G21	Willian W. V. Oliveira	Big Bag	24480	21380	\N	\N	t	+Plástico Maleável & Papelão
677	2025-12-02	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Papel e Papelão	22410	20350	\N	\N	t	\N
1202	2026-04-02	Partage Shopping	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Papelão	14150	11340	\N	2380	t	\N
1270	2026-04-15	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	21110	19830	\N	\N	t	\N
1292	2026-04-20	Reci Borrachas	Jean M. Pinho	QVW5F45	Willian W. V. Oliveira	Pneu	21200	14910	\N	\N	f	\N
682	2025-12-03	Vale - Serra Leste	Olimpio F. de Oliveira	RSF0G51	Willian W. V. Oliveira	Plástico Maleável	18190	16140	\N	\N	t	\N
1310	2026-04-22	IPC	Natanael	HWY4B60	Willian W. V. Oliveira	Plástico	9410	8210	\N	\N	f	PP colorido 4 fardos
668	2025-12-01	Vale - Mina de Carajás	Thiago N. de Araujo	PTJ2973	Willian W. V. Oliveira	Plástico Maleável	18370	16970	\N	\N	t	\N
683	2025-12-03	Taipy Construções	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto	7110	7010	\N	921	t	\N
685	2025-12-03	Energisa	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Madeira	7010	6780	\N	920	t	\N
1325	2026-04-23	Sotreq - Canaã	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Papelão	7860	7320	\N	2614	t	\N
1246	2026-04-13	Tecnoloc	Andnilson da S. Sarafim	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5430	4920	\N	2465	t	\N
1222	2026-04-08	Vale - Mina de Carajás	Cristiano dos R. Silva	RSF0G21	Willian W. V. Oliveira	Plástico	31260	21450	\N	\N	t	\N
554	2025-11-10	Vale - Mina de Carajás	Cristiano dos R. Silva	PTJ2973	Willian W. V. Oliveira	Plástico Rígido	19190	17260	\N	\N	t	\N
559	2025-11-10	Vale - Mina de Carajás	Cristiano dos R. Silva	PTJ2973	Willian W. V. Oliveira	Plástico Rígido	19460	17320	\N	\N	t	+Plástico Maleável
689	2025-12-04	IPC	Gustavo C. Rocha	NCM1F61	Willian W. V. Oliveira	Plástico	24580	18550	\N	\N	f	\N
564	2025-11-12	Vale - Mina de Carajás	Cristiano dos R. Silva	PTJ2973	Willian W. V. Oliveira	Plástico Rígido	19090	17250	\N	\N	t	\N
569	2025-11-13	Vale - Mina de Carajás	Cristiano dos R. Silva	PTJ2973	Willian W. V. Oliveira	Plástico Rígido	24000	21360	\N	\N	t	\N
575	2025-11-13	Vale - Mina de Carajás	Cristiano dos R. Silva	PTJ2973	Willian W. V. Oliveira	Plástico Rígido	24200	21390	\N	\N	t	\N
590	2025-11-14	Vale - Mina de Carajás	Cristiano dos R. Silva	PTJ2973	Willian W. V. Oliveira	Papelão	23400	21160	\N	\N	t	+Papel
641	2025-11-25	Vale - Mina de Carajás	Cristiano dos R. Silva	PTJ2973	Willian W. V. Oliveira	Plástico Rígido	19290	17640	\N	\N	t	\N
698	2025-12-08	Vale - Mina de Carajás	Mateus S. Nascimento	PTJ6212	Willian W. V. Oliveira	Plástico	20050	17640	\N	\N	t	+Papelão
671	2025-12-01	Partage Shopping	Luciano da S. Menedes	NSZ4472	Willian W. V. Oliveira	Misto	11480	9990	\N	\N	t	\N
676	2025-12-02	Litucera	Luciano da S. Menedes	PEM4D23	Willian W. V. Oliveira	Misto	25320	13650	\N	\N	f	CR913
701	2025-12-08	Sotreq - Parauapebas	Jean M. Pinho	QVW5F45	Willian W. V. Oliveira	Madeira	16120	14240	\N	994	t	\N
702	2025-12-08	Vale - Serra Leste	Carlos D. D. Gomes	NWD7433	Willian W. V. Oliveira	Plástico Rígido	19460	15570	\N	\N	t	\N
684	2025-12-03	Partage Shopping	Luciano da S. Menedes	NSZ4472	Willian W. V. Oliveira	Orgânico	11460	10030	\N	\N	t	\N
649	2025-11-26	Litucera	Rafael da S. Bezerra	PRZ3D34	Willian W. V. Oliveira	Misto	24420	14190	\N	\N	f	CR911
708	2025-12-10	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico Rígido	24210	19720	\N	\N	t	\N
709	2025-12-10	Vale - Mina de Carajás	Mateus S. Nascimento	PTJ6212	Willian W. V. Oliveira	Plástico Rígido	19400	17580	\N	\N	t	\N
696	2025-12-05	Partage Shopping	Luciano da S. Menedes	RWW7D96	Willian W. V. Oliveira	Orgânico	13820	12700	\N	\N	t	\N
703	2025-12-09	Plangecon	Luciano da S. Menedes	RWW7D96	Willian W. V. Oliveira	Papelão	13190	13060	\N	995	t	\N
673	2025-12-02	Vale - Mina de Carajás	Thiago N. de Araujo	PTJ6212	Willian W. V. Oliveira	Plástico Rígido	19720	17340	\N	\N	t	\N
686	2025-12-03	Vale - Mina de Carajás	Thiago N. de Araujo	PTJ6212	Willian W. V. Oliveira	Plástico Rígido	20200	17800	\N	\N	t	\N
697	2025-12-08	Vale - Mina de Carajás	Thiago N. de Araujo	RSF0G21	Willian W. V. Oliveira	Plástico Maleável	24840	21430	\N	\N	t	\N
712	2025-12-11	Vale - Mina de Carajás	Thiago N. de Araujo	RSF0G21	Willian W. V. Oliveira	Big Bag	23540	21460	\N	\N	t	\N
659	2025-11-27	Canopus Veículos	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	12240	12120	\N	10491	t	\N
716	2025-12-11	Geominas	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto	6720	6630	\N	1044	t	\N
717	2025-12-11	Geominas	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Plástico	6630	6590	\N	1044	t	\N
741	2025-12-16	Litucera	Rafael da S. Bezerra	PRZ3D34	Willian W. V. Oliveira	Misto	23480	13960	\N	\N	f	CR911
746	2025-12-16	Partage Shopping	Rafael da S. Bezerra	PRZ3D34	Willian W. V. Oliveira	Papelão	14930	11860	\N	1089	t	\N
1181	2026-03-31	IPC	Antonio A. S. Alberto	OON4D23	Willian W. V. Oliveira	Plástico	27310	18650	\N	\N	f	\N
1203	2026-04-02	Energisa	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Madeira	8400	7170	\N	2367	t	\N
1247	2026-04-11	IPC	Ruan	PSC8H77	\N	Plástico	25300	16960	\N	\N	f	\N
714	2025-12-11	Tecnoloc	Luciano da S. Menedes	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	7220	5340	\N	1041	t	\N
1293	2026-04-20	Plangecon	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Plástico	12950	12900	\N	2588	t	\N
1311	2026-04-22	IPC	Natanael	HWY4B60	Willian W. V. Oliveira	Plástico	10130	9410	\N	\N	f	PVC
756	2025-12-16	Sotreq - Parauapebas	Rafael da S. Bezerra	PRZ3D34	Willian W. V. Oliveira	Madeira	16240	13760	\N	1090	t	\N
1326	2026-04-23	Corex - Antas Norte	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Sucata Eletrônica	13630	13010	\N	2615	t	\N
753	2025-12-16	Sotreq - Canaã	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Borracha Industrial	7430	7190	\N	1087	t	\N
740	2025-12-16	IPC	Hygo	HWY4B60	Willian W. V. Oliveira	Plástico	11690	7040	\N	\N	f	PVC
742	2025-12-15	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico Rígido	21190	20020	\N	\N	t	\N
743	2025-12-15	Vale - Mina de Carajás	Mateus S. Nascimento	PTJ6212	Willian W. V. Oliveira	Plástico Rígido	18850	17430	\N	\N	t	\N
730	2025-12-15	Vale - Mina de Carajás	Mateus S. Nascimento	PTJ6212	Willian W. V. Oliveira	Papelão	19200	17500	\N	\N	t	+Plástico
1225	2026-04-08	Geosol	Andnilson da S. Sarafim	SCA9I45	Willian W. V. Oliveira	Misto de CSAO	9670	6680	\N	2442	t	\N
739	2025-12-16	Leopel	Adilson M. Silva	RKX0J35	Willian W. V. Oliveira	Papelão	45160	19510	\N	\N	f	\N
718	2025-12-11	Tecnoloc	Luciano da S. Menedes	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5340	5010	\N	1041	t	\N
745	2025-12-16	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Papelão	22310	19890	\N	\N	t	\N
749	2025-12-16	Sotreq - Canaã	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Papelão	8010	7770	\N	1087	t	\N
750	2025-12-16	Sotreq - Canaã	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Plástico	7770	7670	\N	1087	t	\N
751	2025-12-16	Sotreq - Canaã	Rui M. F. Castro	MWI4I17	Willian W. V. Oliveira	Sucata Metálica Ferrosa	7670	7510	\N	1087	t	\N
752	2025-12-16	Sotreq - Canaã	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto	7510	7430	\N	1087	t	\N
754	2025-12-16	Sotreq - Canaã	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Madeira	7190	6670	\N	1087	t	\N
919	2026-01-29	Plangecon	Elissando C de. Sales	NSZ4472	Willian W. V. Oliveira	Misto	9650	9540	\N	1496	t	\N
757	2025-12-16	Vale - Mina de Carajás	Wilson C. Amorim	RSF0G21	Willian W. V. Oliveira	Papelão	24390	21360	\N	\N	t	\N
758	2025-12-16	Sandvik	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	8610	6670	\N	1093	t	\N
759	2025-12-17	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico Rígido	21460	19800	\N	\N	t	\N
934	2026-01-30	Aena	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Misto	5670	5060	\N	1537	t	\N
721	2025-12-12	Plangecon	Luciano da S. Menedes	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5910	5120	\N	1046	t	\N
944	2026-02-02	Harpia	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	7440	5300	\N	1539	t	\N
949	2026-02-04	Geosol	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	8220	5410	\N	1586	t	\N
770	2025-12-18	Vale - Mina de Carajás	Mateus S. Nascimento	PTJ6212	Willian W. V. Oliveira	Plástico Rígido	18960	17340	\N	\N	t	\N
985	2026-02-13	Hidral Press	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5340	5100	\N	1690	t	\N
987	2026-02-13	Aena	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Misto	5690	5100	\N	1743	t	\N
990	2026-02-13	Tecnoloc	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	8270	5510	\N	1748	t	\N
1272	2026-04-15	Sotreq - Parauapebas	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Madeira	15890	13520	\N	\N	t	\N
744	2025-12-16	Vale - Salobo	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Madeira	16270	13630	\N	\N	t	Arara Azul
720	2025-12-12	Canopus Veículos	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	12800	12640	\N	1049	t	\N
1204	2026-04-02	Epiroc	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Plástico	13710	12970	\N	2373	t	\N
1226	2026-04-08	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	20900	19820	\N	\N	t	\N
1248	2026-04-13	IPC	Ruan	PSC8H77	Willian W. V. Oliveira	Plástico	27140	16930	\N	\N	f	\N
1182	2026-03-31	Sotreq - Parauapebas	Evandro J. de Oliveira	JBH0E45	Willian W. V. Oliveira	Madeira	15730	13510	\N	\N	t	\N
1327	2026-04-23	Corex - Antas Norte	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13960	13630	\N	2615	t	\N
1294	2026-04-20	Plangecon	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Papelão	12900	12740	\N	2588	t	\N
785	2025-12-23	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Big Bag	21740	19620	\N	\N	t	\N
786	2025-12-23	Vale - Mina de Carajás	Mateus S. Nascimento	PTJ6212	Willian W. V. Oliveira	Plástico Rígido	19820	17850	\N	\N	t	\N
1312	2026-04-22	IPC	Natanael	HWY4B60	Willian W. V. Oliveira	Plástico	10370	10130	\N	\N	f	PP branco 1 fardo
802	2025-12-30	Vale - Serra Leste	Thiago N. de Araujo	PYO0C47	Willian W. V. Oliveira	Plástico	15140	13070	\N	\N	t	\N
790	2025-12-29	Vale - Mina de Carajás	Mateus S. Nascimento	PTJ6212	Willian W. V. Oliveira	Plástico Rígido	19550	18000	\N	\N	t	\N
807	2026-01-05	Vale - Mina de Carajás	Cristiano dos R. Silva	PTJ6212	Willian W. V. Oliveira	Papel e Papelão	20120	17890	\N	\N	t	\N
792	2025-12-29	Prefeitura de Parauapebas	Wendol L. B. Santos	RWT4E53	Willian W. V. Oliveira	Misto	17900	\N	\N	\N	f	\N
776	2025-12-19	Esco	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Madeira	13390	13160	\N	1122	t	\N
823	2026-01-07	Vale - Mina de Carajás	Cristiano dos R. Silva	PTJ2973	Willian W. V. Oliveira	Plástico	18950	17810	\N	\N	t	Rígido
827	2026-01-07	Vale - Mina de Carajás	Cristiano dos R. Silva	PTJ6212	Willian W. V. Oliveira	Plástico	21340	18050	\N	\N	t	Maleável e Big Bag
797	2025-12-30	Vale - Mina de Carajás	Wilson C. Amorim	RSF0G21	Willian W. V. Oliveira	Plástico	24240	21080	\N	\N	t	\N
798	2025-12-30	Armac	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	7720	6900	\N	1175	t	\N
799	2025-12-30	Armac	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto	6900	6570	\N	1175	t	\N
800	2025-12-30	Vale - Mina de Carajás	Mateus S. Nascimento	PTJ6212	Willian W. V. Oliveira	Papelão	20270	18020	\N	\N	t	\N
801	2025-12-30	Vale - Mina de Carajás	Wilson C. Amorim	RSF0G21	Willian W. V. Oliveira	Papelão	24830	21160	\N	\N	t	\N
1273	2026-04-15	Corex - Pedra Branca	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Sucata de Cobre	14870	12900	\N	\N	t	Cabos
748	2025-12-15	Sotreq - Canaã	Luciano da S. Menedes	MWI4I17	Willian W. V. Oliveira	Papelão	6300	5920	\N	1062	t	\N
994	2026-02-16	Geosol	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5990	5090	\N	1783	t	\N
1006	2026-02-19	Traterra	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	6200	5550	\N	1803	t	\N
1009	2026-02-19	Partage Shopping	Elissando C de. Sales	NSZ4472	Willian W. V. Oliveira	Orgânico	11020	10000	\N	1813	t	\N
808	2026-01-06	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico Rígido	20920	19500	\N	\N	t	\N
809	2026-01-06	IPC	Hygo	MPY9F29	Willian W. V. Oliveira	Plástico	8880	7010	\N	\N	f	PVC
810	2026-01-06	IPC	Hygo	MPY9F29	Willian W. V. Oliveira	Plástico	12970	8880	\N	\N	f	PP (Preto e Colorido)
811	2026-01-06	IPC	Hygo	MPY9F29	Willian W. V. Oliveira	Plástico	13650	12970	\N	\N	f	PP (Branco)
1007	2026-02-19	Plangecon	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5550	5250	\N	1809	t	\N
1133	2026-03-20	AC Parceria e Terraplanagem	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Pneu	6540	5000	\N	2195	t	\N
1144	2026-03-24	Plangecon	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	6190	5330	\N	2243	t	\N
814	2026-01-06	IPC	Hygo	MPY9F29	Willian W. V. Oliveira	Plástico	15070	13650	\N	\N	f	PEAD
815	2026-01-06	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	21830	19550	\N	\N	t	Big Bag
1155	2026-03-25	Hita	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Madeira	6050	5440	\N	2260	t	\N
1156	2026-03-25	Hita	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Misto	5440	5150	\N	2260	t	\N
781	2025-12-22	Litucera	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Misto	23210	12970	\N	\N	f	CR913
818	2026-01-06	Ômega Service	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	7890	6950	\N	1203	t	\N
819	2026-01-06	Ômega Service	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto	6800	6710	\N	1203	t	\N
820	2026-01-06	Ômega Service	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Orgânico	6710	6680	\N	1203	t	\N
821	2026-01-06	Ômega Service	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Papelão	6680	6650	\N	1203	t	\N
822	2026-01-06	Ômega Service	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Plástico	6650	6610	\N	1203	t	\N
803	2025-12-31	Litucera	Evandro J. de Oliveira	PRZ3D34	Willian W. V. Oliveira	Misto	26720	13960	\N	\N	f	CR911
765	2025-12-17	Geominas	Luciano da S. Menedes	MWI4I17	Willian W. V. Oliveira	Plástico	5140	5110	\N	1098	t	\N
761	2025-12-17	Geosol	Luciano da S. Menedes	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5370	4920	\N	1095	t	\N
760	2025-12-17	Geosol	Luciano da S. Menedes	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	7960	5370	\N	1095	t	\N
764	2025-12-17	Geominas	Luciano da S. Menedes	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5220	5140	\N	1098	t	\N
766	2025-12-17	Geominas	Luciano da S. Menedes	MWI4I17	Willian W. V. Oliveira	Misto	5110	4980	\N	1098	t	\N
828	2026-01-07	Vale - Mina de Carajás	Wilson C. Amorim	RSF0G21	Willian W. V. Oliveira	Papel e Papelão	24610	21370	\N	\N	t	\N
831	2026-01-08	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	21860	20240	\N	\N	t	Rígido
767	2025-12-17	Geominas	Luciano da S. Menedes	MWI4I17	Willian W. V. Oliveira	Orgânico	4980	4890	\N	1098	t	\N
771	2025-12-18	Aena	Luciano da S. Menedes	MWI4I17	Willian W. V. Oliveira	Misto	5650	4890	\N	1107	t	\N
789	2025-12-29	Partage Shopping	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Papelão	14810	11860	\N	\N	t	\N
833	2026-01-08	IPC	Fabio D. Gomes	LQV6326	Willian W. V. Oliveira	Plástico	32570	16460	\N	\N	f	Big Bag 33 Fardos
793	2025-12-29	Sotreq - Parauapebas	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Madeira	16300	13560	\N	\N	t	\N
836	2026-01-09	Tasa Lubrificantes	Ricardo L. Silva	JUQ7J53	Willian W. V. Oliveira	Óleo	9130	8180	\N	\N	f	\N
834	2026-01-09	Leopel	Carlos Gustavo	FWY1G97	Willian W. V. Oliveira	Papelão	44630	19550	\N	\N	f	42 Fardos
837	2026-01-09	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	21540	20030	\N	\N	t	\N
839	2026-01-12	Vale - Salobo	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto	7030	6900	\N	1247	t	Arara Azul
840	2026-01-12	Vale - Salobo	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Papelão	6900	6870	\N	1247	t	Arara Azul
841	2026-01-12	Vale - Salobo	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Plástico	6870	6660	\N	1247	t	Arara Azul
842	2026-01-12	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	22170	20050	\N	\N	t	\N
1205	2026-04-02	Epiroc	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Papelão	12970	12820	\N	2373	t	\N
1227	2026-04-08	Reuse	Albino	SZM0B25	Willian W. V. Oliveira	Plástico	18260	14600	\N	\N	f	\N
1249	2026-04-13	Civil Master	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	14450	12950	\N	2488	t	\N
847	2026-01-13	Sandvik	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	8760	8160	\N	1255	t	\N
849	2026-01-13	Vale - Serra Leste	Thiago N. de Araujo	PYO0C47	Willian W. V. Oliveira	Plástico	15510	14050	\N	\N	t	\N
851	2026-01-14	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Papelão	22100	20310	\N	\N	t	\N
1295	2026-04-20	Reci Borrachas	Jean M. Pinho	QVW5F45	Willian W. V. Oliveira	Pneu	18360	14910	\N	\N	f	\N
848	2026-01-13	Friboi Frigorifico JBS	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Cavaco	43990	21060	\N	\N	f	\N
855	2026-01-15	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	29920	20260	\N	\N	t	Rígido
886	2026-01-23	Vale - Serra Leste	Thiago N. de Araujo	PYO0C47	Willian W. V. Oliveira	Plástico	14010	13260	\N	\N	t	\N
1183	2026-03-31	Corex - Antas Norte	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13590	13210	\N	\N	t	\N
859	2026-01-15	Sotreq - Canaã	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Plástico	7090	7040	\N	1360	t	\N
858	2026-01-15	Sotreq - Canaã	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Papelão	7150	7090	\N	1360	t	\N
861	2026-01-15	Sotreq - Canaã	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto	7040	6820	\N	1360	t	\N
864	2026-01-16	Reuse	Albino	SZM0B25	Willian W. V. Oliveira	Plástico	16180	14730	\N	\N	f	\N
1328	2026-04-23	Sotreq - Canaã	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Madeira	7320	6600	\N	2614	t	\N
867	2026-01-16	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	23310	20300	\N	\N	t	\N
1274	2026-04-15	Geosol	Andnilson da S. Sarafim	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	7330	4940	\N	2528	t	\N
881	2026-01-22	Vale - Mina de Carajás	Gilson R. dos Santos	PTJ6771	Willian W. V. Oliveira	Plástico	18340	17570	\N	\N	t	\N
1307	2026-04-22	Plangecon	Andnilson da S. Sarafim	NSZ4472	Willian W. V. Oliveira	Sucata de Aluminio	9610	9430	\N	2603	t	\N
872	2026-01-19	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	21990	20270	\N	\N	t	\N
873	2026-01-19	Geosol	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	10460	9820	\N	1365	t	Coleta: 16/01
874	2026-01-19	Geosol	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de CSAO	9820	7150	\N	1365	t	Coleta: 16/01
6	2025-06-12	Sotreq - Parauapebas	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Madeira	15570	12840	\N	9687	t	CR924
117	2025-07-16	Litucera	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Misto	26070	13640	\N	\N	f	CR913
1302	2026-04-22	Friboi Frigorifico JBS	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Cavaco	49990	21510	\N	\N	f	\N
31	2025-06-20	Sotreq - Parauapebas	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Madeira	14350	13270	\N	9717	t	CR924
44	2025-06-27	Sotreq - Parauapebas	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Madeira	15420	12890	\N	9748	t	CR924
48	2025-06-27	Litucera	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Misto	22710	13480	\N	\N	f	CR911
879	2026-01-22	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	27020	20060	\N	\N	t	\N
835	2026-01-09	Cerâmica Carajás	Luciano da S. Menedes	PRZ3D34	Willian W. V. Oliveira	Cavaco	43240	21350	\N	\N	f	\N
854	2026-01-15	Friboi Frigorifico JBS	Luciano da S. Menedes	PRZ3D34	Willian W. V. Oliveira	Cavaco	40560	21350	\N	\N	f	\N
30	2025-06-20	Partage Shopping	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Papelão	14790	11610	\N	9715	t	Gaiola
883	2026-01-22	Vale - Mina de Carajás	Jose A. G. da Silva	RSF0F31	Willian W. V. Oliveira	Plástico	22500	20510	\N	\N	t	\N
72	2025-07-07	Litucera	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Misto	24010	13950	\N	\N	f	CR913
887	2026-01-23	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	21750	19980	\N	\N	t	\N
880	2026-01-22	Vale - Mina de Carajás	Jose A. G. da Silva	RSF0F31	Willian W. V. Oliveira	Plástico	22710	20510	\N	\N	t	\N
884	2026-01-22	Friboi Frigorifico JBS	Luciano da S. Menedes	PRZ3D34	Willian W. V. Oliveira	Cavaco	42540	21350	\N	\N	f	\N
850	2026-01-14	Friboi Frigorifico JBS	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Cavaco	44540	21060	\N	\N	f	\N
857	2026-01-15	Frigol	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Misto	26850	21360	\N	\N	t	\N
892	2026-01-23	Friboi Frigorifico JBS	Wendol L. B. Santos	RWT4E53	Willian W. V. Oliveira	Cavaco	45460	21190	\N	\N	f	\N
843	2026-01-12	Epiroc	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Papelão	13730	13410	\N	1242	t	\N
856	2026-01-15	Frigol	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Cinzas	21540	13810	\N	\N	t	\N
925	2026-01-29	Sotreq - Canaã	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Madeira	7460	6860	\N	1498	t	\N
893	2026-01-23	Transloc	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de CSAO	10142	7120	\N	1440	t	Desconto aplicado 78kg tambor (PB: 10220)
894	2026-01-26	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	3850	\N	151029204606	\N	t	\N
1329	2026-04-23	Vale - Serra Leste	Olimpio F. de Oliveira	RSF0G51	Willian W. V. Oliveira	Papelão	19100	16040	\N	\N	t	\N
1250	2026-04-13	Geosol	Andnilson da S. Sarafim	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5790	5380	\N	2490	t	\N
1296	2026-04-20	Rip	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13190	12620	\N	2589	t	\N
1206	2026-04-06	Vale - Mina Igarapé Bahia	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Madeira	19130	13620	\N	\N	t	\N
1228	2026-04-08	Geominas	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Madeira	12780	12480	\N	2448	t	\N
904	2026-01-27	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	20980	19810	\N	\N	t	\N
1275	2026-04-16	IPC	Paulo	JJD6G46	Willian W. V. Oliveira	Papelão	40280	18100	\N	\N	f	\N
1313	2026-04-22	IPC	Natanael	HWY4B60	Willian W. V. Oliveira	Plástico	12800	10370	\N	\N	f	IBC
929	2026-01-30	Vale - Mina de Carajás	Antonio W da. Conceição	PTJ4957	Willian W. V. Oliveira	Plástico Rígido	21070	18860	\N	\N	t	\N
911	2026-01-28	Sotreq - Parauapebas	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Madeira	16670	13540	\N	\N	t	\N
946	2026-02-02	Vale - Mina de Carajás	Antonio W da. Conceição	PTJ4957	Willian W. V. Oliveira	Plástico	24230	18960	\N	\N	t	\N
926	2026-01-30	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	20820	19630	\N	\N	t	\N
896	2026-01-26	Vale - Mina de Carajás	Cristiano dos R. Silva	PTJ6212	Willian W. V. Oliveira	Plástico	24590	17770	\N	\N	t	\N
931	2026-01-30	Partage Shopping	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Papelão	13770	11450	\N	\N	t	\N
933	2026-01-30	Sotreq - Parauapebas	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Madeira	15750	13510	\N	\N	t	\N
940	2026-01-30	Litucera	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Misto	25520	13630	\N	\N	f	CR913
943	2026-01-30	Cerâmica Carajás	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Cavaco	41720	22250	\N	\N	f	\N
915	2026-01-29	Friboi Frigorifico JBS	Wendol L. B. Santos	RWT4E53	Willian W. V. Oliveira	Cavaco	42510	21190	\N	\N	f	\N
941	2026-01-30	Vale - Mina de Carajás	Cristiano dos R. Silva	PTJ6212	Willian W. V. Oliveira	Plástico	19040	17810	\N	\N	t	\N
1184	2026-03-31	Vale - Mina de Carajás	Francinaldo L. da Silva	PTJ6212	Willian W. V. Oliveira	Papel e Papelão	20060	17480	\N	\N	t	\N
924	2026-01-29	KGR - Base Matriz	Elissando C de. Sales	NSZ4472	Willian W. V. Oliveira	Sucata Metálica Ferrosa	11600	10010	\N	\N	t	\N
914	2026-01-28	FLSmidth	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	6120	5330	\N	1492	t	\N
913	2026-01-28	Hidral Press	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	6550	6120	\N	1493	t	\N
935	2026-01-30	IPC	Hidelmario M. Lima	QMF9J23	Willian W. V. Oliveira	Plástico Rígido	25340	24620	\N	\N	f	PP (Colorido)
912	2026-01-28	Taipy Construções	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	6630	6550	\N	1494	t	\N
910	2026-01-28	Plangecon	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5680	4940	\N	1491	t	\N
908	2026-01-28	Vale - Mina de Carajás	Gilson R. dos Santos	PTJ6771	Willian W. V. Oliveira	Papel e Papelão	18540	16420	\N	\N	t	\N
936	2026-01-30	IPC	Hidelmario M. Lima	QMF9J23	Willian W. V. Oliveira	Plástico Rígido	27000	25340	\N	\N	f	PVC
917	2026-01-29	Plangecon	Elissando C de. Sales	NSZ4472	Willian W. V. Oliveira	Papelão	10070	10010	\N	1496	t	\N
937	2026-01-30	IPC	Hidelmario M. Lima	QMF9J23	Willian W. V. Oliveira	Plástico Rígido	27840	27000	\N	\N	f	PP (Branco)
918	2026-01-29	Plangecon	Elissando C de. Sales	NSZ4472	Willian W. V. Oliveira	Plástico	10010	9910	\N	1496	t	\N
938	2026-01-30	IPC	Hidelmario M. Lima	QMF9J23	Willian W. V. Oliveira	Plástico Rígido	29600	27840	\N	\N	f	PEAD
928	2026-01-30	Vale - Serra Leste	Francinaldo L. da Silva	NWD7433	Willian W. V. Oliveira	Papel e Papelão	16440	14820	\N	\N	t	\N
945	2026-02-02	Vale - Mina de Carajás	Gilson R. dos Santos	PTJ6212	Willian W. V. Oliveira	Plástico	24600	20150	\N	\N	t	\N
895	2026-01-26	Vale - Mina de Carajás	Jose A. G. da Silva	RSF0F31	Willian W. V. Oliveira	Plástico	2150	\N	151029203978	\N	t	\N
932	2026-01-30	Reuse	\N	SZU3B98	Willian W. V. Oliveira	Plástico	15640	14670	\N	\N	f	\N
927	2026-01-30	IPC	Hidelmario M. Lima	QMF9J23	Willian W. V. Oliveira	Plástico Rígido	24620	22470	\N	\N	f	PP (Preto)
942	2026-01-30	Vale - Mina de Carajás	Jose A. G. da Silva	RSF0F31	Willian W. V. Oliveira	Plástico	23110	20450	\N	\N	t	\N
898	2026-01-26	Ômega Service	Luciano da S. Menedes	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	6100	5370	\N	1459	t	\N
903	2026-01-26	Geosol	Luciano da S. Menedes	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	8020	4920	\N	1465	t	\N
905	2026-01-27	Friboi Frigorifico JBS	Luciano da S. Menedes	PRZ3D34	Willian W. V. Oliveira	Cavaco	43530	21350	\N	\N	f	\N
948	2026-02-03	Ômega Service	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	7790	7050	\N	1579	t	\N
950	2026-02-04	Vale - Mina de Carajás	Wilson C. Amorim	RSF0G21	Willian W. V. Oliveira	Plástico	24450	21460	\N	\N	t	\N
1011	2026-02-19	Frigol	Wendol L. B. Santos	RWT4E53	Willian W. V. Oliveira	Cinzas	17030	14090	\N	\N	t	\N
951	2026-02-04	Vale - Mina de Carajás	Wilson C. Amorim	RSF0G21	Willian W. V. Oliveira	Plástico	24230	21420	\N	\N	t	\N
1207	2026-04-06	Vale - Mina de Carajás	Elenilson L. Santos	UJM9G12	Willian W. V. Oliveira	Plástico	15640	13330	\N	\N	t	\N
955	2026-02-05	Vale - Mina de Carajás	Wilson C. Amorim	RSF0G21	Willian W. V. Oliveira	Plástico	24860	21380	\N	\N	t	\N
983	2026-02-13	Vale - Mina de Carajás	Gilson R. dos Santos	PTJ6212	Willian W. V. Oliveira	Plástico	21250	19770	\N	\N	t	\N
1251	2026-04-13	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	23110	19440	\N	\N	t	\N
1229	2026-04-08	Votorantim	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Cavaco	46850	21510	\N	\N	f	\N
996	2026-02-18	Vale - Mina de Carajás	Gilson R. dos Santos	PTJ6212	Willian W. V. Oliveira	Papel e Papelão	23040	19750	\N	\N	t	\N
1314	2026-04-22	Geosol	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	15140	13040	\N	2601	t	\N
975	2026-02-11	Condomínio Nova Vida	Mateus da S. Araújo	NSZ4472	Willian W. V. Oliveira	Misto	10420	9610	\N	1688	t	\N
952	2026-02-05	Vale - Mina de Carajás	Antonio W da. Conceição	PTJ4957	Willian W. V. Oliveira	Plástico	25180	18700	\N	\N	t	\N
967	2026-02-09	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Papel e Papelão	23680	19610	\N	\N	t	\N
977	2026-02-11	Traterra	Mateus da S. Araújo	NSZ4472	Willian W. V. Oliveira	Misto	10150	9630	\N	1689	t	MIsto+Contaminado
973	2026-02-11	Vale - Mina de Carajás	Antonio W da. Conceição	PTJ4957	Willian W. V. Oliveira	Papel e Papelão	22050	18770	\N	\N	t	\N
980	2026-02-12	Vale - Mina de Carajás	Antonio W da. Conceição	PTJ4957	Willian W. V. Oliveira	Plástico	26470	18700	\N	\N	t	\N
972	2026-02-11	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Papel e Papelão	21580	19370	\N	\N	t	\N
965	2026-02-09	Vale - Mina de Carajás	Cristiano dos R. Silva	PTJ6771	Willian W. V. Oliveira	Papel e Papelão	22200	17740	\N	\N	t	\N
971	2026-02-10	Vale - Mina de Carajás	Cristiano dos R. Silva	PTJ6771	Willian W. V. Oliveira	Plástico	20350	17910	\N	\N	t	\N
968	2026-02-10	Vale - Mina de Carajás	Jose A. G. da Silva	RSF0F31	Willian W. V. Oliveira	Papel e Papelão	22920	20440	\N	\N	t	\N
1185	2026-03-31	Corex - Antas Norte	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Papelão	13210	12880	\N	\N	t	\N
991	2026-02-13	Vale - Mina de Carajás	Jose A. G. da Silva	RSF0F31	Willian W. V. Oliveira	Plástico	27100	18080	\N	\N	t	\N
974	2026-02-11	Vale - Mina de Carajás	Cristiano dos R. Silva	PTJ6771	Willian W. V. Oliveira	Plástico	26560	17820	\N	\N	t	\N
956	2026-02-05	Geosol	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	8000	5580	\N	1601	t	\N
957	2026-02-06	Sotreq - Parauapebas	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Madeira	15670	13510	\N	1605	t	\N
960	2026-02-06	Litucera	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Misto	20190	13630	\N	\N	f	CR911
719	2025-12-11	VIX Ambiental	Mateus da S. Araújo	QVW5F45	Willian W. V. Oliveira	Misto de Perigosos	27960	13920	\N	\N	f	CR921
982	2026-02-12	Tecnoloc	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	6150	5340	\N	1736	t	\N
970	2026-02-10	Geosol	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5600	5020	\N	1670	t	\N
988	2026-02-13	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	26300	19390	\N	\N	t	\N
992	2026-02-13	VIX Ambiental	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Misto de Perigosos	26500	13510	\N	\N	f	CR919
1276	2026-04-16	Corex - Pedra Branca	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	7730	6720	\N	2526	t	\N
978	2026-02-11	Sotreq - Parauapebas	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Madeira	15170	13510	\N	1721	t	\N
979	2026-02-11	Geosol	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	8350	5390	\N	1695	t	\N
998	2026-02-18	Cerâmica Carajás	Wendol L. B. Santos	RWT4E53	Willian W. V. Oliveira	Cavaco	42950	21190	\N	\N	f	\N
981	2026-02-12	Geosol	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	6770	6150	\N	1727	t	\N
976	2026-02-11	Vale - Salobo	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Madeira	14230	13510	\N	\N	t	Arara Azul
1008	2026-02-19	Sotreq - Parauapebas	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Madeira	16500	13400	\N	1807	t	\N
1002	2026-02-19	IPC	Natanael	HWY4B60	Willian W. V. Oliveira	Plástico	8240	7040	\N	\N	f	PP (Preto)
1001	2026-02-18	Partage Shopping	Jean M. Pinho	PRZ3D34	Willian W. V. Oliveira	Papelão	14750	12530	\N	\N	t	\N
1003	2026-02-19	IPC	Natanael	HWY4B60	Willian W. V. Oliveira	Plástico	9180	8240	\N	\N	f	PP (Colorido)
1004	2026-02-19	IPC	Natanael	HWY4B60	Willian W. V. Oliveira	Plástico	10420	9180	\N	\N	f	PVC
1005	2026-02-19	IPC	Natanael	HWY4B60	Willian W. V. Oliveira	Plástico	14490	10420	\N	\N	f	PEAD
1010	2026-02-19	Litucera	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Misto	24890	13400	\N	\N	f	CR913
1330	2026-04-23	Partage Shopping	Luciano da S. Menedes	RWZ9B70	Willian W. V. Oliveira	Papelão	13940	11280	\N	\N	t	\N
993	2026-02-16	Friboi Frigorifico JBS	Luciano da S. Menedes	PRZ3D34	Willian W. V. Oliveira	Cavaco	45180	21350	\N	\N	f	\N
1297	2026-04-20	Corex - Pedra Branca	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	12930	12410	\N	\N	t	\N
963	2026-02-09	Corex - Pedra Branca	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Plástico	7000	6650	\N	1604	t	\N
1012	2026-02-19	Frigol	Wendol L. B. Santos	RWT4E53	Willian W. V. Oliveira	Misto	15680	14090	\N	\N	t	\N
1013	2026-02-20	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	20870	20000	\N	\N	t	\N
1208	2026-04-06	KGR - Base Matriz	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Madeira	12890	12480	\N	\N	t	\N
1065	2026-03-05	Dionata Cristiano Guarda	Luciano da S. Menedes	PRZ3D34	Willian W. V. Oliveira	Composto Orgânico	29780	13790	\N	\N	f	CR929
1019	2026-02-23	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	22190	20370	\N	\N	t	\N
1230	2026-04-09	Agropecuária Oliveira	Elielson	QVH8F03	Willian W. V. Oliveira	\N	38280	29550	\N	\N	f	Pesagem para terceiros
1186	2026-04-01	Friboi Frigorifico JBS	Evandro J. de Oliveira	JBH0E45	Willian W. V. Oliveira	Cavaco	42780	21360	\N	\N	f	\N
1315	2026-04-23	Plangecon	Andnilson da S. Sarafim	NSZ4472	Willian W. V. Oliveira	Madeira	9850	9480	\N	\N	t	\N
1252	2026-04-13	IPC	Natanael	HWY4B60	Willian W. V. Oliveira	Plástico	9070	7150	\N	\N	f	PP preto 10 fardos
1025	2026-03-13	VIX Ambiental	\N	JBH0E45	Willian W. V. Oliveira	Misto de Perigosos	28060	13510	\N	\N	f	CR921
1277	2026-04-16	Geosol	\N	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	6800	5070	\N	2550	t	\N
1066	2026-03-05	Dionata Cristiano Guarda	Luciano da S. Menedes	PRZ3D34	Willian W. V. Oliveira	Composto Orgânico	27280	13790	\N	\N	f	CR914
1331	2026-04-24	Armac	Andnilson da S. Sarafim	NSZ4472	Willian W. V. Oliveira	Madeira	12300	11140	\N	\N	t	\N
1014	2026-02-20	Vale - Mina de Carajás	Antonio W da. Conceição	PTJ6212	Willian W. V. Oliveira	Plástico	26820	17480	\N	\N	t	\N
1051	2026-02-27	Vale - Mina de Carajás	Antonio W da. Conceição	PTJ6212	Willian W. V. Oliveira	Plástico	22330	20020	\N	\N	t	\N
1029	2026-02-24	Geosol	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de CSAO	10290	7190	\N	1859	t	\N
1020	2026-02-23	Vale - Mina de Carajás	Cristiano dos R. Silva	RSF0G21	Willian W. V. Oliveira	Papel e Papelão	25490	21600	\N	\N	t	\N
1032	2026-02-24	Geosol	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	10700	10290	\N	1859	t	\N
1034	2026-02-25	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	21800	19780	\N	\N	t	\N
1045	2026-02-26	Sandvik	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	9860	5520	\N	1867	t	\N
1043	2026-02-26	IPC	Rodrigo de Jesus	ARJ3F53	Willian W. V. Oliveira	Papelão	44870	18950	\N	\N	f	\N
1039	2026-02-25	Auto Posto Vale Verde Filial	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	7200	5120	\N	1861	t	\N
1047	2026-02-04	Vale - Salobo	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Misto	5260	5120	\N	1587	t	Arara Azul
1036	2026-02-25	IPC	Messias A. Silva	IRJ3E56	Willian W. V. Oliveira	Plástico	27940	18390	\N	\N	f	Big Bag 19 Fardos
1048	2026-02-26	Sandvik	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	7240	5420	\N	1867	t	\N
1052	2026-02-27	Aena	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Misto	5680	5100	\N	1908	t	\N
1046	2026-02-26	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	22150	19960	\N	\N	t	\N
1038	2026-02-25	IPC	Juliano C. P. Alves	QJB0C64	Willian W. V. Oliveira	Plástico	27620	17560	\N	\N	f	Maleável 12 Fardos
1055	2026-03-02	Sandvik	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	7930	5330	\N	1933	t	\N
1041	2026-02-26	Litucera	Wendol L. B. Santos	RWT4E53	Willian W. V. Oliveira	Misto	27600	14090	\N	\N	f	CR911
1023	2026-02-23	Sotreq - Canaã	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Madeira	7880	6780	\N	1834	t	\N
1018	2026-02-20	Cerâmica Carajás	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Cavaco	46330	21510	\N	\N	f	\N
1049	2026-02-26	Vale - Serra Leste	Ageu F. Alves	RSF0G51	Willian W. V. Oliveira	Papel e Papelão	19030	18390	\N	\N	t	\N
1026	2026-02-24	Sotreq - Parauapebas	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Madeira	15720	13600	\N	1849	t	\N
1056	2026-03-03	Traterra	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5610	5250	\N	1937	t	\N
1053	2026-02-27	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	22310	19580	\N	\N	t	\N
1054	2026-03-02	Tasa Lubrificantes	Ricardo L. Silva	JUQ7J53	Willian W. V. Oliveira	Óleo	13360	8070	\N	\N	f	\N
1060	2026-03-05	Aena	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Pneu	6010	5110	\N	1951	t	\N
1069	2026-03-06	Sotreq - Parauapebas	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Madeira	16030	13410	\N	2010	t	\N
1067	2026-03-05	Dionata Cristiano Guarda	Luciano da S. Menedes	PRZ3D34	Willian W. V. Oliveira	Composto Orgânico	50780	21350	\N	\N	f	Tara estimada (21.350)
1062	2026-03-05	AC Parceria e Terraplanagem	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	8340	6920	\N	1970	t	\N
1063	2026-03-05	Plangecon	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	7800	7090	\N	1999	t	\N
1064	2026-03-05	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Papel e Papelão	21820	19800	\N	\N	t	\N
1057	2026-03-03	Vale - Mina de Carajás	Thiago N. de Araujo	PYO0C47	Willian W. V. Oliveira	Papel e Papelão	16370	13440	\N	\N	t	\N
1404	2026-07-28	Votorantim	Wesley	RRQ8D06	Willian W. V. Oliveira	Cavaco	49360	22480	\N	\N	f	\N
1033	2026-02-24	Friboi Frigorifico JBS	Rafael da S. Bezerra	RWZ9B70	Willian W. V. Oliveira	Cavaco	48000	21510	\N	\N	f	\N
1015	2026-02-20	Epiroc	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Papel e Papelão	14130	13960	\N	1815	t	\N
1298	2026-04-20	Corex - Pedra Branca	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Sucata de Cobre	13030	12410	\N	\N	t	\N
1042	2026-02-26	Corex - Pedra Branca	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	8040	6650	\N	1860	t	\N
1187	2026-04-01	Vale - Mina de Carajás	Elenilson L. Santos	UJM9G12	Willian W. V. Oliveira	Papelão	16580	13440	\N	\N	t	\N
1070	2026-03-06	Friboi Frigorifico JBS	Wendol L. B. Santos	RWT4E53	Willian W. V. Oliveira	Cavaco	47400	21190	\N	\N	f	\N
1074	2026-03-06	Geosol	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5620	5120	\N	2013	t	\N
1104	2026-03-13	Sandvik	Lindon	SZU3B98	Willian W. V. Oliveira	Sucata Metálica Ferrosa	34080	14800	\N	\N	t	Sucata de Manganês
1105	2026-03-13	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	20650	19420	\N	\N	t	\N
1253	2026-04-13	IPC	Natanael	HWY4B60	Willian W. V. Oliveira	Plástico	10180	9070	\N	\N	f	PP colorido
1278	2026-04-16	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Papelão	22780	19730	\N	\N	t	\N
1231	2026-04-09	Vale - Mina de Carajás	Francinaldo L. da Silva	PTJ6212	Willian W. V. Oliveira	Plástico	19930	17700	\N	\N	t	\N
1076	2026-03-09	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	21750	19460	\N	\N	t	\N
1078	2026-03-09	Posto Cidade Jardim	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	6150	5320	\N	2023	t	\N
1079	2026-03-09	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	20680	19660	\N	\N	t	\N
1299	2026-04-23	VIX Ambiental	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Misto de Perigosos	27260	13510	\N	\N	f	CR927
1090	2026-03-11	Geosol	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	8290	5350	\N	2035	t	\N
1098	2026-03-13	Sotreq - Canaã	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Misto	5980	5780	\N	2074	t	\N
1101	2026-03-13	Sotreq - Canaã	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Papelão	6620	6076	\N	2074	t	\N
1100	2026-03-13	Sotreq - Canaã	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Madeira	5780	5170	\N	2074	t	\N
1106	2026-03-16	Aena	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Misto	5770	5050	\N	2101	t	\N
1332	2026-04-24	Intertek	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	17900	13130	\N	\N	t	\N
1209	2026-04-06	Ômega Service	Andnilson da S. Sarafim	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	6870	6150	\N	2381	t	\N
1316	2026-04-23	Plangecon	Andnilson da S. Sarafim	NSZ4472	Willian W. V. Oliveira	RCC	12020	10130	\N	\N	t	\N
1077	2026-03-09	Vale - Mina de Carajás	Antonio W da. Conceição	PTJ6212	Willian W. V. Oliveira	Papel e Papelão	19950	17550	\N	\N	t	\N
1082	2026-03-10	Vale - Mina de Carajás	Antonio W da. Conceição	PTJ6212	Willian W. V. Oliveira	Plástico	19450	17830	\N	\N	t	\N
245	2025-08-21	Friboi Frigorifico JBS	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Cavaco	46790	21500	\N	\N	f	\N
1093	2026-03-12	Sandvik	Lindon	SZU3B98	Willian W. V. Oliveira	Sucata Metálica Ferrosa	35120	14990	\N	\N	t	Sucata de Manganês
1094	2026-03-12	Partage Shopping	Wendol L. B. Santos	RWT4E53	Willian W. V. Oliveira	Papelão	14640	12530	\N	\N	t	\N
1095	2026-03-12	Sandvik	Lindon	SZU3B98	Willian W. V. Oliveira	Sucata Metálica Ferrosa	32870	15080	\N	\N	t	Sucata de Manganês
1096	2026-03-12	Sotreq - Parauapebas	Wendol L. B. Santos	RWT4E53	Willian W. V. Oliveira	Madeira	15930	14090	\N	\N	t	\N
254	2025-08-25	Litucera	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Misto	23000	13880	\N	\N	f	CR919
270	2025-08-27	Alterosa Pneus	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Cavaco	40780	21550	\N	\N	f	\N
1099	2026-03-13	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	21780	19550	\N	\N	t	\N
1075	2026-03-06	Cerâmica Carajás	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Cavaco	46660	21510	\N	\N	f	\N
1102	2026-03-13	VIX Ambiental	\N	JBH0E45	Willian W. V. Oliveira	Misto de Perigosos	28410	13510	\N	\N	f	CR919
1123	2026-03-18	Sotreq - Parauapebas	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Madeira	16080	13410	\N	2159	t	\N
1103	2026-03-13	Litucera	\N	JBH0E45	Willian W. V. Oliveira	Misto	27510	13510	\N	\N	f	CR920
274	2025-08-28	Partage Shopping	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Papelão	14510	11650	\N	10051	t	Gaiola
1108	2026-03-16	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Papel e Papelão	22870	19310	\N	\N	t	\N
1173	2026-03-31	Litucera	Evandro J. de Oliveira	JBH0E45	Willian W. V. Oliveira	Misto	28160	13510	\N	\N	f	CR911
1110	2026-03-16	Vale - Mina de Carajás	Carlos D. D. Gomes	SNI0G27	Willian W. V. Oliveira	Plástico	16350	13740	\N	\N	t	\N
1107	2026-03-16	Sandvik	Wendol L. B. Santos	RWT4E53	Willian W. V. Oliveira	Sucata Metálica Ferrosa	33410	13740	\N	\N	t	Sucata de Manganês
336	2025-09-16	Vale - Salobo	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Madeira	15230	12640	\N	\N	t	Arara Azul
1111	2026-03-16	Sandvik	Wendol L. B. Santos	RWT4E53	Willian W. V. Oliveira	Sucata Metálica Ferrosa	32940	14090	\N	\N	t	Sucata de Manganês
1112	2026-03-16	Sandvik	Elionai	OJK9I55	Willian W. V. Oliveira	Sucata Metálica Ferrosa	23580	16800	\N	\N	t	Sucata de Manganês
341	2025-09-12	Sotreq - Parauapebas	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Madeira	13880	12980	\N	10132	t	\N
1080	2026-03-09	Vale - Serra Leste	Francinaldo L. da Silva	NWD7433	Willian W. V. Oliveira	Papel e Papelão	17400	15620	\N	\N	t	\N
1433	2026-08-04	Leopel	Wellington P. da Silva	JJU6398	Willian W. V. Oliveira	Papelão	37620	18790	\N	\N	f	\N
1120	2026-03-18	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	20520	19720	\N	\N	t	\N
1125	2026-03-19	Geominas	Rui M. F. Castro	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	6830	6290	\N	2172	t	\N
1126	2026-03-19	FLSmidth	Rui M. F. Castro	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	6210	5070	\N	2173	t	\N
1124	2026-03-19	IPC	Edmilson de Mattos	ISJ7E93	Willian W. V. Oliveira	Papelão	44760	17270	\N	\N	f	45 Fardos - Empresa Notável
710	2025-12-10	Geosol	Jonathas S. Nunes	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5390	5110	\N	1014	t	\N
713	2025-12-11	Condomínio Nova Vida	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	14410	13420	\N	1029	t	\N
1127	2026-03-19	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	25920	19940	\N	\N	t	\N
1163	2026-03-26	Sotreq - Parauapebas	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Madeira	15950	13410	\N	\N	t	\N
1132	2026-03-20	Litucera	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Misto	27760	13410	\N	\N	f	CR911
1129	2026-03-19	Frigol	Wendol L. B. Santos	RWT4E53	Willian W. V. Oliveira	Cinzas	23380	14150	\N	2187	t	\N
1130	2026-03-19	Frigol	Wendol L. B. Santos	RWT4E53	Willian W. V. Oliveira	Misto	16310	14150	\N	2187	t	\N
1131	2026-03-20	Vale - Serra Leste	Carlos D. D. Gomes	NWD7433	Willian W. V. Oliveira	Plástico	16760	14910	\N	\N	t	\N
1136	2026-03-20	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	23890	19870	\N	\N	t	\N
1161	2026-03-26	IPC	Josue Carneiro	AUF7F93	Willian W. V. Oliveira	Plástico	35910	23000	\N	\N	f	Maleável Colorido
1162	2026-03-26	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	21260	19570	\N	\N	t	\N
1254	2026-04-13	IPC	Natanael	HWY4B60	Willian W. V. Oliveira	Plástico	11540	10180	\N	\N	f	PVC 6 Fardos
1164	2026-03-26	IPC	Josue Carneiro	AUF7F93	Willian W. V. Oliveira	Plástico	39740	35910	\N	\N	f	Maleável Misto
1166	2026-03-27	Cerâmica Carajás	Luciano da S. Menedes	PRZ3D34	Willian W. V. Oliveira	Cavaco	44720	21350	\N	\N	f	\N
1138	2026-03-23	Agropecuária Oliveira	Elielson	QVH8F03	\N	\N	45800	33340	\N	\N	f	Pesagem para terceiros
1139	2026-03-24	Vale - Mina de Carajás	Emerson L. Simões	NWD7433	Willian W. V. Oliveira	Plástico	16550	15170	\N	\N	t	\N
1165	2026-03-27	Vale - Mina de Carajás	Carlos D. D. Gomes	SNI0G27	Willian W. V. Oliveira	Plástico	15760	13850	\N	\N	t	\N
1279	2026-04-16	KGR - Base Matriz	Luciano da S. Menedes	RWT4E53	Willian W. V. Oliveira	Composto Orgânico	24920	13690	\N	\N	f	Doação p/ Centro Tecnológico de Agricultura Familiar
1142	2026-03-24	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Papelão	23900	19680	\N	\N	t	\N
1188	2026-04-01	IPC	Antonio A. S. Alberto	OON4D23	Willian W. V. Oliveira	Plástico	25470	18560	\N	\N	f	\N
1167	2026-03-30	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	22140	19510	\N	\N	t	\N
1210	2026-04-06	Traterra	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Papelão	13980	13630	\N	2392	t	\N
450	2025-10-08	Sotreq - Canaã	Jonathas S. Nunes	SCA9I45	Willian W. V. Oliveira	Madeira	8100	6720	\N	10270	t	\N
1300	2026-04-23	Litucera	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Misto	26560	13510	\N	\N	f	CR919
1147	2026-03-24	Corex - Pedra Branca	Adalberto M. Ferreira	JBH1I08	Willian W. V. Oliveira	Misto	19390	16100	\N	\N	t	Pneus
1160	2026-03-26	Geosol	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	8450	5450	\N	2262	t	\N
1152	2026-03-25	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	23310	19690	\N	\N	t	\N
1232	2026-04-09	Rip	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	15760	15320	\N	2455	t	\N
1157	2026-03-26	IPC	Josue Carneiro	AUF7F93	Willian W. V. Oliveira	Plástico	23000	18490	\N	\N	f	Maleável Transparente
455	2025-10-09	Sotreq - Canaã	Jonathas S. Nunes	MWI4I17	Willian W. V. Oliveira	Papelão	6830	6600	\N	10271	t	\N
457	2025-10-09	Sotreq - Canaã	Jonathas S. Nunes	MWI4I17	Willian W. V. Oliveira	Sucata Metálica Ferrosa	6600	5800	\N	10271	t	\N
458	2025-10-09	Sotreq - Canaã	Jonathas S. Nunes	MWI4I17	Willian W. V. Oliveira	Borracha Industrial	5800	5470	\N	10271	t	\N
459	2025-10-09	Sotreq - Canaã	Jonathas S. Nunes	MWI4I17	Willian W. V. Oliveira	Plástico	5470	5300	\N	10271	t	\N
460	2025-10-09	Sotreq - Canaã	Jonathas S. Nunes	MWI4I17	Willian W. V. Oliveira	Misto	5300	5080	\N	10271	t	\N
464	2025-10-14	Condomínio Nova Vida	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13340	12660	\N	10279	t	\N
468	2025-10-16	Geosol	Jonathas S. Nunes	NSZ4472	Willian W. V. Oliveira	Misto	11320	10000	\N	10301	t	\N
469	2025-10-16	Canopus Veículos	Jonathas S. Nunes	NSZ4472	Willian W. V. Oliveira	Misto	9590	9460	\N	10283	t	\N
471	2025-10-16	Sandvik	Jonathas S. Nunes	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	8160	6830	\N	10306	t	\N
472	2025-10-17	Rip - Galpão	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	RCC	14140	12830	\N	10311	t	\N
476	2025-10-17	Esco	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Madeira	13160	12750	\N	10320	t	\N
477	2025-10-20	CKTR	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	14270	13860	\N	10328	t	\N
478	2025-10-20	Sotreq - Parauapebas	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	RCC	13860	12860	\N	10327	t	\N
479	2025-10-20	Epiroc	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Papelão	13350	13080	\N	10329	t	\N
1134	2026-03-20	Plangecon	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto de Perigosos	12740	12340	\N	2207	t	\N
1135	2026-03-20	KGR - Pátio 2	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	14310	12610	\N	2208	t	\N
1141	2026-03-24	Intertek	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	17290	12910	\N	2106	t	Coleta dia 17-03
1143	2026-03-24	Condomínio Nova Vida	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13800	12800	\N	2242	t	\N
1145	2026-03-24	Corex - Pedra Branca	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Misto	15200	13410	\N	\N	t	Plástico PEAD
1150	2026-03-25	Vale - Mina de Carajás	Cristiano dos R. Silva	RSF0G21	Willian W. V. Oliveira	Plástico	29490	21570	\N	\N	t	\N
1140	2026-03-24	Corex - Antas Norte	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	14340	12910	\N	2226	t	\N
1333	2026-04-24	Geosol	Edcarlos P. Macedo	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	9040	5410	\N	2612	t	\N
1317	2026-04-23	Plangecon	Andnilson da S. Sarafim	NSZ4472	Willian W. V. Oliveira	Madeira	9980	9500	\N	\N	t	\N
1128	2026-03-19	Geosol	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	8690	5490	\N	2186	t	\N
1153	2026-03-25	Aena	Elissando C de. Sales	MWI4I17	Willian W. V. Oliveira	Misto	5660	5080	\N	2253	t	\N
1137	2026-03-24	VIX Ambiental	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Misto de Perigosos	25300	13410	\N	\N	f	CR913
482	2025-10-21	Condomínio Nova Vida	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13220	12410	\N	10323	t	\N
485	2025-10-21	Sandvik	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Papelão	12830	12630	\N	10341	t	\N
486	2025-10-21	Plangecon	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto de Perigosos	13960	12860	\N	10337	t	\N
488	2025-10-22	FLSmidth	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Plástico	13700	13430	\N	10342	t	\N
489	2025-10-22	FLSmidth	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13430	13260	\N	10342	t	\N
490	2025-10-22	FLSmidth	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Madeira	13780	13540	\N	10342	t	\N
491	2025-10-22	FLSmidth	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Papelão	13540	13420	\N	10342	t	\N
493	2025-10-23	Canopus Veículos	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	12450	12330	\N	10324	t	\N
495	2025-10-24	Plangecon	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Plástico	12890	12730	\N	10347	t	\N
496	2025-10-24	Plangecon	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Papelão	12730	12640	\N	10347	t	\N
499	2025-10-24	KGR - Base Matriz	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Madeira	12730	12370	\N	\N	t	\N
501	2025-10-27	Traterra	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13450	12800	\N	10362	t	\N
502	2025-10-27	Traterra	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Papelão	12800	12720	\N	10362	t	\N
506	2025-10-28	Civil Master	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13700	12630	\N	10366	t	\N
508	2025-10-28	Condomínio Nova Vida	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	12800	12180	\N	10358	t	\N
511	2025-10-29	Geominas	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Madeira	13480	13050	\N	10374	t	\N
512	2025-10-29	Geominas	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13050	12600	\N	10374	t	\N
513	2025-10-29	PA PME Gabinete do Comando Geral	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	12430	12250	\N	10378	t	\N
519	2025-10-30	Geosol	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	14440	12580	\N	10380	t	\N
521	2025-10-30	Armac	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Madeira	13430	13040	\N	10384	t	\N
522	2025-10-30	Canopus Veículos	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13040	12580	\N	10361	t	\N
532	2025-11-04	Traterra	Jonathas S. Nunes	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5460	5120	\N	10404	t	\N
533	2025-11-04	Condomínio Nova Vida	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13370	12660	\N	10393	t	\N
534	2025-11-04	Plangecon	Jonathas S. Nunes	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	6100	5360	\N	10406	t	\N
537	2025-11-04	Geosol	Jonathas S. Nunes	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	8720	7930	\N	10409	t	\N
541	2025-11-05	Armac	Jonathas S. Nunes	MWI4I17	Willian W. V. Oliveira	Misto	5140	4930	\N	10417	t	\N
544	2025-11-06	Rip - Escritório	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	14010	13660	\N	10418	t	\N
545	2025-11-06	Canopus Veículos	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13660	13330	\N	10397	t	\N
549	2025-11-07	Intertek	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	16280	12520	\N	10420	t	\N
553	2025-11-07	Aena	Jonathas S. Nunes	MWI4I17	Willian W. V. Oliveira	Misto	5450	5110	\N	10421	t	\N
560	2025-11-11	Geosol	Jonathas S. Nunes	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	8060	5110	\N	10430	t	\N
562	2025-11-11	Epiroc	Jonathas S. Nunes	SZJ0E10	Willian W. V. Oliveira	Papelão	13050	12700	\N	\N	t	\N
567	2025-11-11	Condomínio Nova Vida	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13430	12640	\N	10441	t	\N
579	2025-11-13	Sandvik	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Papelão	13360	13010	\N	10451	t	\N
577	2025-11-13	Sandvik	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Madeira	13970	13360	\N	10451	t	\N
594	2025-11-17	PA PME Gabinete do Comando Geral	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	12550	12330	\N	10462	t	\N
595	2025-11-17	Vale - S11D	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	12740	12240	\N	\N	t	\N
608	2025-11-18	Rip - Galpão	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	14380	14020	\N	10473	t	\N
610	2025-11-18	Epiroc	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Papelão	13110	12950	\N	10474	t	\N
611	2025-11-18	Armac	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Madeira	12400	12290	\N	10472	t	\N
609	2025-11-18	Condomínio Nova Vida	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	14020	13200	\N	10458	t	\N
651	2025-11-27	Plangecon	Jonathas S. Nunes	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	6160	5390	\N	10509	t	\N
665	2025-11-28	Esco	Jonathas S. Nunes	NSZ4472	Willian W. V. Oliveira	Madeira	11120	10360	\N	10522	t	\N
667	2025-11-28	Esco	Jonathas S. Nunes	NSZ4472	Willian W. V. Oliveira	Madeira	10290	10070	\N	10522	t	\N
695	2025-12-05	Traterra	Jonathas S. Nunes	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5800	5260	\N	976	t	\N
678	2025-12-02	Epiroc	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Papelão	13880	13640	\N	\N	t	\N
675	2025-12-02	Partage Shopping	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Orgânico	13890	12900	\N	\N	t	\N
694	2025-12-05	Aena	Jonathas S. Nunes	MWI4I17	Willian W. V. Oliveira	Misto	5780	5160	\N	974	t	\N
679	2025-12-02	Epiroc	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Plástico	13640	13320	\N	\N	t	\N
680	2025-12-02	Epiroc	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Papelão	12180	\N	\N	\N	t	\N
681	2025-12-02	Condomínio Nova Vida	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	12970	12160	\N	\N	t	\N
687	2025-12-03	CCBN	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	14430	13900	\N	\N	t	\N
690	2025-12-04	Canopus Veículos	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13440	13230	\N	\N	t	\N
691	2025-12-04	Partage Shopping	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Orgânico	13230	12630	\N	\N	t	\N
692	2025-12-04	Esco	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Pó de Varrição	14070	12150	\N	929	t	\N
699	2025-12-08	Geosol	Jonathas S. Nunes	SCA9I45	Willian W. V. Oliveira	Misto de CSAO	11110	8540	\N	986	t	\N
700	2025-12-08	Geosol	Jonathas S. Nunes	SCA9I45	Willian W. V. Oliveira	Misto de CSAO	17100	8540	\N	986	t	\N
705	2025-12-09	Geosol	Jonathas S. Nunes	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	11430	5530	\N	996	t	\N
688	2025-12-03	CCBN	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Madeira	13900	12750	\N	\N	t	\N
711	2025-12-10	Geosol	Jonathas S. Nunes	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	8500	5530	\N	1028	t	\N
693	2025-12-04	Civil Master	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	14290	13420	\N	\N	t	\N
715	2025-12-11	Esco	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Madeira	13850	13160	\N	1043	t	\N
722	2025-12-12	KGR - Pátio 2	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	14170	12470	\N	\N	t	\N
723	2025-12-12	KGR - Pátio 2	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13100	12390	\N	\N	t	\N
726	2025-12-12	KGR - Pátio 2	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Sucata Eletrônica	16560	13130	\N	\N	t	\N
727	2025-12-12	Sandvik	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Madeira	13840	13450	\N	1057	t	\N
728	2025-12-12	Sandvik	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Papelão	13450	13080	\N	1057	t	\N
729	2025-12-15	Sotreq - Parauapebas	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Sucata de Cobre	11290	9660	\N	1061	t	\N
732	2025-12-15	Epiroc	Jonathas S. Nunes	NSZ4472	Willian W. V. Oliveira	Madeira	10920	10430	\N	1074	t	\N
733	2025-12-15	Epiroc	Jonathas S. Nunes	NSZ4472	Willian W. V. Oliveira	Papelão	10430	10060	\N	1074	t	\N
731	2025-12-15	Rip - Escritório	Jonathas S. Nunes	NSZ4472	Willian W. V. Oliveira	Misto	10320	9630	\N	1060	t	\N
755	2025-12-16	Condomínio Nova Vida	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13430	12900	\N	1085	t	\N
762	2025-12-17	Geosol	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13860	13050	\N	1099	t	\N
768	2025-12-17	FLSmidth	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Papelão	13410	13230	\N	1096	t	\N
769	2025-12-17	FLSmidth	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13230	12990	\N	1096	t	\N
772	2025-12-18	CCBN	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	16330	14250	\N	1108	t	\N
774	2025-12-19	CCBN	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Madeira	14250	12880	\N	1108	t	\N
775	2025-12-19	Esco	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	RCC	17620	13390	\N	1122	t	\N
778	2025-12-19	Geominas	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Madeira	15260	14630	\N	1126	t	\N
779	2025-12-19	Geominas	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	14630	12850	\N	1126	t	\N
780	2025-12-19	Canopus Veículos	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	12520	12450	\N	1132	t	\N
782	2025-12-22	PA PME Gabinete do Comando Geral	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	12940	12480	\N	\N	t	\N
783	2025-12-22	Epiroc	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Plástico	13090	12950	\N	\N	t	\N
784	2025-12-23	Condomínio Nova Vida	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13190	12280	\N	\N	t	\N
787	2025-12-24	Cindertech	Jonathas S. Nunes	SCA9I45	Willian W. V. Oliveira	Misto	6880	6700	\N	\N	f	Resíduos de Explosivos
788	2025-12-29	Hidral Press	Jonathas S. Nunes	NSZ4472	Willian W. V. Oliveira	Misto	12130	11640	\N	1174	t	\N
791	2025-12-29	Rip - Galpão	Jonathas S. Nunes	NSZ4472	Willian W. V. Oliveira	Misto	10360	9850	\N	1176	t	\N
796	2025-12-30	Condomínio Nova Vida	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13350	12710	\N	1183	t	\N
804	2025-12-31	Canopus Veículos	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	12850	12620	\N	1187	t	\N
805	2026-01-05	Aena	Jonathas S. Nunes	MWI4I17	Willian W. V. Oliveira	Misto	5670	5000	\N	1188	t	\N
806	2026-01-05	KGR - Base Matriz	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Sucata Metálica Ferrosa	14590	13130	\N	\N	t	\N
813	2026-01-06	Plangecon	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Plástico	13070	12970	\N	\N	t	\N
812	2026-01-06	Plangecon	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Papelão	13150	13070	\N	\N	t	\N
816	2026-01-06	Intertek	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	17390	14020	\N	1201	t	\N
817	2026-01-06	Condomínio Nova Vida	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	14020	13070	\N	1200	t	\N
824	2026-01-07	Energisa	Jonathas S. Nunes	MWI4I17	Willian W. V. Oliveira	Madeira	5590	5170	\N	1209	t	\N
826	2026-01-07	FLSmidth	Jonathas S. Nunes	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	7110	6080	\N	1216	t	\N
829	2026-01-07	Intertek	Jonathas S. Nunes	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5970	5060	\N	1215	t	\N
830	2026-01-07	Vale - Serra Leste	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13430	13190	\N	\N	t	\N
832	2026-01-08	Geosol	Jonathas S. Nunes	SCA9I45	Willian W. V. Oliveira	Misto de CSAO	10200	7050	\N	1220	t	\N
838	2026-01-12	Plangecon	Jonathas S. Nunes	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	6110	5380	\N	1240	t	\N
844	2026-01-12	Canopus Veículos	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13410	13160	\N	1243	t	\N
846	2026-01-13	Sandvik	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Papelão	13280	13070	\N	1254	t	\N
845	2026-01-13	Condomínio Nova Vida	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	14140	13280	\N	1253	t	\N
852	2026-01-14	Sotreq - Canaã	Jonathas S. Nunes	MWI4I17	Willian W. V. Oliveira	Papelão	6410	5970	\N	1260	t	\N
853	2026-01-14	Sotreq - Canaã	Jonathas S. Nunes	MWI4I17	Willian W. V. Oliveira	Madeira	5970	5180	\N	1260	t	\N
865	2026-01-16	Aena	Jonathas S. Nunes	MWI4I17	Willian W. V. Oliveira	Misto	5660	5150	\N	1363	t	\N
868	2026-01-16	CKTR	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13580	13000	\N	1366	t	\N
869	2026-01-16	Canopus Veículos	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13070	13000	\N	1367	t	\N
870	2026-01-16	KGR - Base Matriz	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Madeira	13230	12770	\N	\N	t	\N
876	2026-01-21	Condomínio Nova Vida	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	15060	13980	\N	1400	t	\N
877	2026-01-21	Geominas	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13980	12810	\N	1401	t	\N
882	2026-01-22	Rip	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	18240	17850	\N	1432	t	\N
889	2026-01-23	Intertek	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	17590	14710	\N	\N	t	\N
891	2026-01-23	Esco	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Madeira	13920	13050	\N	1443	t	\N
890	2026-01-23	Geosol	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	15050	13050	\N	1441	t	\N
897	2026-01-26	Civil Master	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	14960	13040	\N	1460	t	\N
899	2026-01-26	Epiroc	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Plástico	13660	13310	\N	1461	t	\N
900	2026-01-26	Epiroc	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Papelão	13310	13150	\N	1461	t	\N
901	2026-01-26	Geosol	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	12980	12530	\N	\N	t	\N
902	2026-01-26	KGR - Pátio 2	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Sucata Metálica Ferrosa	16370	13040	\N	\N	t	\N
906	2026-01-27	Rip	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	14540	13310	\N	1477	t	\N
907	2026-01-27	Condomínio Nova Vida	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13320	12620	\N	1482	t	\N
923	2026-01-30	Canopus Veículos	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13120	12790	\N	1502	t	\N
909	2026-01-28	Geosol	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13360	12880	\N	\N	t	Coleta 23/01
920	2026-01-29	FLSmidth	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Plástico	13610	13410	\N	1500	t	\N
921	2026-01-29	FLSmidth	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13410	13310	\N	1500	t	\N
922	2026-01-29	Sandvik	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13730	13120	\N	1503	t	\N
930	2026-01-30	Geominas	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Madeira	12640	12320	\N	1536	t	\N
939	2026-01-30	Plangecon	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Madeira	13040	12400	\N	1539	t	\N
947	2026-02-03	Condomínio Nova Vida	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13160	12340	\N	1580	t	\N
953	2026-02-05	PA PME Gabinete do Comando Geral	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13600	13230	\N	\N	t	\N
954	2026-02-05	Canopus Veículos	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13230	13110	\N	1598	t	\N
958	2026-02-06	Plangecon	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto de Perigosos	13630	13040	\N	1606	t	\N
962	2026-02-09	KGR - Base Matriz	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Sucata Metálica Ferrosa	13890	12800	\N	\N	t	\N
961	2026-02-06	KGR - Pátio 2	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	14140	12770	\N	\N	t	\N
964	2026-02-09	Hidral Press	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13620	13220	\N	1613	t	\N
966	2026-02-09	Armac	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Madeira	14040	13220	\N	1614	t	\N
995	2026-02-16	Civil Master	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	14290	12990	\N	1786	t	\N
1000	2026-02-18	Plangecon	Jonathas S. Nunes	NSZ4472	Willian W. V. Oliveira	Plástico	9700	9510	\N	1800	t	\N
959	2026-02-06	CKTR	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13050	12770	\N	\N	t	\N
997	2026-02-18	Condomínio Nova Vida	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13200	12430	\N	1789	t	\N
999	2026-02-18	Partage Shopping	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Orgânico	14200	12820	\N	1799	t	\N
1016	2026-02-20	Condomínio Nova Vida	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13960	12690	\N	\N	t	\N
1017	2026-02-20	Geominas	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13280	12310	\N	1826	t	\N
1021	2026-02-23	Partage Shopping	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Orgânico	14460	12780	\N	1833	t	\N
1022	2026-02-23	KGR - Pátio 2	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	14260	12700	\N	1846	t	\N
1024	2026-02-24	Partage Shopping	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Orgânico	13730	12750	\N	\N	t	\N
1027	2026-02-24	Esco	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Madeira	14060	13670	\N	1851	t	\N
1040	2026-02-25	Geosol	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	14730	13390	\N	1863	t	\N
1044	2026-02-26	Canopus Veículos	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13350	12880	\N	1866	t	\N
1028	2026-02-24	Condomínio Nova Vida	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13670	12810	\N	1852	t	\N
1030	2026-02-24	Sandvik	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Papelão	13770	13520	\N	1853	t	\N
1031	2026-02-24	Sandvik	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Plástico	13520	13210	\N	1853	t	\N
1035	2026-02-25	Intertek	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	17700	12810	\N	1855	t	\N
1037	2026-02-25	Geominas	Jonathas S. Nunes	NSZ4472	Willian W. V. Oliveira	Madeira	9880	9500	\N	1864	t	\N
1050	2026-02-26	KGR - Base Matriz	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Madeira	12990	12480	\N	\N	t	\N
1059	2026-03-04	Condomínio Nova Vida	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	16100	15110	\N	1947	t	\N
1061	2026-03-05	Esco	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Madeira	13780	12920	\N	1998	t	\N
1068	2026-03-06	Canopus Veículos	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	12960	12610	\N	1997	t	\N
1071	2026-03-06	Epiroc	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Plástico	14060	13340	\N	2005	t	\N
1072	2026-03-06	Epiroc	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Papelão	13340	13140	\N	2005	t	\N
1073	2026-03-06	Geosol	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	14120	12980	\N	2009	t	\N
1081	2026-03-09	Plangecon	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Madeira	12810	12390	\N	2015	t	\N
1083	2026-03-10	Rip	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13150	12640	\N	\N	t	\N
1084	2026-03-10	FLSmidth	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Plástico	13880	13720	\N	2028	t	\N
1085	2026-03-10	FLSmidth	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Madeira	13720	13220	\N	2028	t	\N
1086	2026-03-11	Rip	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	14460	13950	\N	2025	t	\N
1087	2026-03-11	Condomínio Nova Vida	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13950	13050	\N	2027	t	\N
1088	2026-03-11	Civil Master	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	14220	12880	\N	2007	t	\N
1089	2026-03-11	Civil Master	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	14690	12780	\N	2007	t	\N
1091	2026-03-11	FLSmidth	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Papelão	13490	13330	\N	2037	t	\N
1092	2026-03-11	FLSmidth	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13330	13020	\N	2037	t	\N
1116	2026-03-17	Plangecon	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Papelão	13050	12910	\N	2109	t	\N
1114	2026-03-17	Condomínio Nova Vida	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13800	12550	\N	2107	t	\N
1115	2026-03-17	PA PME Gabinete do Comando Geral	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	12930	12460	\N	\N	t	\N
1117	2026-03-17	Plangecon	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Plástico	12910	12770	\N	2109	t	\N
1118	2026-03-18	Epiroc	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Papelão	13280	13100	\N	2108	t	\N
1119	2026-03-18	Canopus Veículos	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13100	12740	\N	2147	t	\N
1121	2026-03-18	Sandvik	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Madeira	13950	13230	\N	2148	t	\N
1122	2026-03-18	Sandvik	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Papelão	13230	13030	\N	2148	t	\N
916	2026-01-29	Corex - Antas Norte	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13470	12870	\N	1488	t	\N
1148	2026-03-24	Geominas	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	12780	12270	\N	2245	t	\N
1151	2026-03-25	Esco	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Madeira	12540	12190	\N	2249	t	\N
1154	2026-03-25	CKTR	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	12950	12310	\N	2252	t	\N
1158	2026-03-26	Canopus Veículos	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	12610	12220	\N	2265	t	\N
1159	2026-03-26	KGR - Base Matriz	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Sucata Metálica Ferrosa	13400	12620	\N	\N	t	\N
1189	2026-04-01	Sandvik	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Madeira	13810	12950	\N	2358	t	\N
1211	2026-04-06	Traterra	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Plástico	13630	12970	\N	2392	t	\N
1233	2026-04-09	PA PME Gabinete do Comando Geral	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	15320	13360	\N	\N	t	\N
1255	2026-04-13	Condomínio Nova Vida	Jonathas S. Nunes	HWY4B60	Willian W. V. Oliveira	Misto	13360	12400	\N	2492	t	\N
1280	2026-04-16	Geosol	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13410	12830	\N	2551	t	\N
1301	2026-04-22	Cerâmica Carajás	Erilson A. Lima	OTV3J14	Willian W. V. Oliveira	Cavaco	57540	27460	\N	\N	f	\N
1318	2026-04-23	Cerâmica Carajás	Erilson A. Lima	OTV3J14	Willian W. V. Oliveira	Cavaco	56280	27460	\N	\N	f	\N
1334	2026-04-24	Canopus Veículos	Andnilson da S. Sarafim	NSZ4472	Willian W. V. Oliveira	Misto	9550	9360	\N	2620	t	\N
342	2025-09-12	Litucera	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Misto	20500	13640	\N	\N	f	CR913
359	2025-09-17	Sotreq - Parauapebas	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Madeira	15150	12970	\N	10154	t	CR924
363	2025-09-17	Sotreq - Parauapebas	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Sucata Metálica Ferrosa	26600	13200	\N	10160	t	\N
446	2025-10-10	Litucera	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Misto	21780	13200	\N	\N	f	CR919
473	2025-10-17	Sotreq - Parauapebas	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Madeira	14530	12970	\N	10315	t	\N
763	2025-12-17	Litucera	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Misto	24320	12970	\N	\N	f	CR920
860	2026-01-15	Litucera	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Misto	27280	13630	\N	\N	f	CR911
862	2026-01-16	Litucera	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Misto	21030	13630	\N	\N	f	CR913
863	2026-01-16	Partage Shopping	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Papelão	14480	11550	\N	\N	t	\N
866	2026-01-16	Sotreq - Parauapebas	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Madeira	15380	13510	\N	\N	t	\N
871	2026-01-16	Cerâmica Carajás	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Cavaco	41660	22250	\N	\N	f	\N
875	2026-01-19	Friboi Frigorifico JBS	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Cavaco	42560	22250	\N	\N	f	\N
878	2026-01-21	Friboi Frigorifico JBS	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Cavaco	41470	22250	\N	\N	f	\N
885	2026-01-23	Litucera	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Misto	24770	13630	\N	\N	f	CR921
888	2026-01-23	VIX Ambiental	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Misto de Perigosos	24630	13630	\N	\N	f	CR920
777	2025-12-19	Traterra	Luciano da S. Menedes	NSZ4472	Willian W. V. Oliveira	Misto	9880	9460	\N	1130	t	\N
825	2026-01-07	Sotreq - Parauapebas	Luciano da S. Menedes	PRZ3D34	Willian W. V. Oliveira	Madeira	15140	13400	\N	1212	t	CR938
208	2025-08-13	Partage Shopping	Mateus da S. Araújo	RWW7D96	Willian W. V. Oliveira	Misto	13550	12700	\N	9974	t	\N
248	2025-08-21	Sotreq - Parauapebas	Mateus da S. Araújo	PEM4D23	Willian W. V. Oliveira	Madeira	15000	13230	\N	\N	t	CR924
249	2025-08-22	Friboi Frigorifico JBS	Mateus da S. Araújo	PEM4D23	Willian W. V. Oliveira	Cavaco	46130	21500	\N	\N	f	\N
266	2025-08-27	Geosol	Mateus da S. Araújo	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	7960	5010	\N	10043	t	\N
325	2025-09-10	Sotreq - Parauapebas	Mateus da S. Araújo	PEM4D23	Willian W. V. Oliveira	Madeira	15320	13190	\N	10118	t	\N
268	2025-08-27	Civil Master	Mateus da S. Araújo	TVX4I75	Willian W. V. Oliveira	Borracha Industrial	18040	16610	\N	10043	t	Garra
297	2025-09-03	Reciclel Borrachas	Mateus da S. Araújo	TVX4I75	Willian W. V. Oliveira	Borracha Industrial	20330	16610	\N	\N	f	Garra
326	2025-09-10	Litucera	Mateus da S. Araújo	PEM4D23	Willian W. V. Oliveira	Misto	20010	13190	\N	\N	f	CR911
419	2025-10-01	Sotreq - Parauapebas	Mateus da S. Araújo	PEM4D23	Willian W. V. Oliveira	Madeira	16490	13190	\N	10226	t	\N
433	2025-10-03	Cerâmica Carajás	Mateus da S. Araújo	QVW5F45	Willian W. V. Oliveira	Cavaco	48370	21190	\N	\N	f	\N
444	2025-10-08	Litucera	Mateus da S. Araújo	QVW5F45	Willian W. V. Oliveira	Misto	23850	13810	\N	\N	f	CR913
21	2025-06-17	VIX Ambiental	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Misto de Perigosos	25310	13480	\N	\N	f	CR919
52	2025-07-01	Frigol	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Misto	16160	13690	\N	\N	t	CR917
19	2025-06-17	Sotreq - Parauapebas	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Madeira	15480	13070	\N	9707	t	CR924
53	2025-07-01	Frigol	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Cinzas	15540	13680	\N	\N	t	CR914
70	2025-07-04	Sotreq - Parauapebas	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Madeira	14880	13260	\N	9788	t	CR924
143	2025-07-25	Litucera	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Misto	28860	13640	\N	\N	f	CR911
88	2025-07-09	Sotreq - Parauapebas	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Madeira	15520	12870	\N	9805	t	CR924
207	2025-08-13	Friboi Frigorifico JBS	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Cavaco	44520	20860	\N	\N	f	CR901 & CR912
209	2025-08-14	Correias Mercúrio	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Cavaco	43060	21300	\N	\N	f	CR901 & CR912
258	2025-08-26	Cerâmica Carajás	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Cavaco	47420	21060	\N	\N	f	\N
329	2025-09-10	Vale - S11D	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Orgânico	21320	12900	\N	\N	t	CR936
1220	2026-04-07	Corex - Pedra Branca	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Sucata Metálica Ferrosa	25590	13520	\N	\N	t	\N
334	2025-09-11	Cerâmica Carajás	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Cavaco	50320	21060	\N	\N	f	\N
193	2025-08-07	VIX Ambiental	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Misto de Perigosos	27780	13450	\N	\N	f	CR919
794	2025-12-29	VIX Ambiental	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Misto de Perigosos	25310	13350	\N	\N	f	CR919
357	2025-09-16	Condomínio Nova Vida	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Misto	10200	9480	\N	10149	t	\N
358	2025-09-17	Intertek	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Misto	12980	9480	\N	10151	t	\N
361	2025-09-17	Geominas	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	RCC	10930	10270	\N	10152	t	\N
362	2025-09-17	Geominas	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Madeira	10270	9950	\N	10152	t	\N
364	2025-09-17	Sandvik	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Papelão	11020	10810	\N	10158	t	\N
365	2025-09-17	Sandvik	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Madeira	10810	10010	\N	10158	t	\N
366	2025-09-18	Esco	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Madeira	9790	9430	\N	10164	t	\N
368	2025-09-18	Esco	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Madeira	9880	9450	\N	10166	t	\N
369	2025-09-18	Esco	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Madeira	10090	9690	\N	10166	t	\N
370	2025-09-18	Canopus Veículos	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Misto	9560	9450	\N	10168	t	\N
373	2025-09-19	Geosol	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Misto	10860	9950	\N	10169	t	\N
383	2025-09-23	Epiroc	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Papelão	10610	10490	\N	10186	t	\N
384	2025-09-23	Epiroc	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Madeira	10490	10010	\N	10186	t	\N
390	2025-09-24	FLSmidth	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Misto	10540	10460	\N	10189	t	\N
391	2025-09-24	FLSmidth	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Papelão	10460	10360	\N	10189	t	\N
395	2025-09-24	PA PME Gabinete do Comando Geral	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Misto	11210	10860	\N	10191	t	CR935
396	2025-09-24	Condomínio Nova Vida	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Misto	10860	9910	\N	10178	t	\N
400	2025-09-25	Canopus Veículos	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Misto	9830	9620	\N	10181	t	\N
402	2025-09-25	Armac	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Plástico	9960	9620	\N	10201	t	\N
418	2025-09-30	Epiroc	Wanderson G. M. de Souza	RWW7D96	Willian W. V. Oliveira	Papelão	13470	12880	\N	10222	t	\N
420	2025-10-01	Geosol	Wanderson G. M. de Souza	RWW7D96	Willian W. V. Oliveira	Misto	13950	12890	\N	10225	t	\N
421	2025-10-02	Canopus Veículos	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Misto	9980	9450	\N	10209	t	\N
422	2025-10-02	Sandvik	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Papelão	10920	10710	\N	10234	t	\N
423	2025-10-02	Sandvik	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Madeira	10710	10090	\N	10234	t	\N
424	2025-10-02	Sandvik	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Plástico	9940	9770	\N	10234	t	\N
427	2025-10-02	Geominas	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Misto	10300	9620	\N	10238	t	\N
434	2025-10-06	Rip - Escritório	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Misto	13280	12850	\N	10247	t	\N
435	2025-10-06	Rip - Galpão	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Misto	13380	12850	\N	10247	t	\N
436	2025-10-07	Plangecon	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Papelão	10030	9970	\N	10248	t	\N
437	2025-10-07	Plangecon	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Plástico	9970	9850	\N	10248	t	\N
439	2025-10-07	Condomínio Nova Vida	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Misto	10290	9520	\N	10242	t	\N
440	2025-10-07	Intertek	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Pó de Amostra	11000	9480	\N	10261	t	\N
442	2025-10-07	KGR - Pátio 2	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Misto	11500	9800	\N	10257	t	\N
443	2025-10-08	Rip - Galpão	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	RCC	13830	10190	\N	10266	t	\N
447	2025-10-08	KGR - Base Matriz	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Madeira	9850	9530	\N	\N	t	\N
448	2025-10-08	KGR - Base Matriz	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Sucata Metálica Ferrosa	10260	9450	\N	\N	t	\N
452	2025-10-08	Epiroc	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Plástico	10110	10050	\N	10268	t	\N
453	2025-10-08	Epiroc	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Papelão	10050	9900	\N	10268	t	\N
456	2025-10-09	Canopus Veículos	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Misto	9530	9500	\N	10245	t	\N
461	2025-10-10	Hidral Press	Wanderson G. M. de Souza	NSZ4472	Willian W. V. Oliveira	Misto	9790	9430	\N	10272	t	\N
462	2025-10-13	Aena	Wanderson G. M. de Souza	MWI4I17	Willian W. V. Oliveira	Misto	5900	5220	\N	10280	t	\N
1338	2026-07-16	Armac	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	7390	7010	\N	3534	t	\N
1339	2026-07-16	Armac	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto	7010	6730	\N	3534	t	\N
1340	2026-07-16	Esco	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	Madeira	9790	9430	\N	3538	t	\N
1341	2026-07-16	Epiroc	Eduardo dos S. Campos	RWW7D96	Willian W. V. Oliveira	Papelão	12320	12220	\N	3537	t	\N
1342	2026-07-16	FLSmidth	Eduardo dos S. Campos	RWW7D96	Willian W. V. Oliveira	Papelão	12950	12870	\N	\N	t	\N
1346	2026-07-17	Rip	Eduardo dos S. Campos	RWW7D96	Willian W. V. Oliveira	Misto	13750	13260	\N	3613	t	\N
1347	2026-07-17	Geominas	Eduardo dos S. Campos	RWW7D96	Willian W. V. Oliveira	Misto	12540	12320	\N	3617	t	\N
1343	2026-07-16	FLSmidth	Eduardo dos S. Campos	RWW7D96	Willian W. V. Oliveira	Plástico	12420	12290	\N	\N	t	\N
1344	2026-07-16	FLSmidth	Eduardo dos S. Campos	RWW7D96	Willian W. V. Oliveira	Misto	12940	12800	\N	\N	t	\N
1345	2026-07-17	Vale - Mina de Carajás	Cristiano dos R. Silva	RSF0G21	Willian W. V. Oliveira	Plástico Rígido	26400	20770	\N	\N	t	\N
1349	2026-07-17	Sotreq - Parauapebas	Andnilson da S. Sarafim	PRZ3D34	Willian W. V. Oliveira	Madeira	15510	13600	\N	\N	t	\N
1348	2026-07-17	Vale - S11D	Elenilson L. Santos	UJM9G12	Willian W. V. Oliveira	Plástico	24410	21510	\N	\N	t	\N
1350	2026-07-17	FLSmidth	Eduardo dos S. Campos	MWI4I17	Willian W. V. Oliveira	Madeira	13100	13050	\N	3622	t	\N
1353	2026-07-17	Armac	Edcarlos P. Macedo	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5920	5240	\N	3621	t	\N
1352	2026-07-17	Corex - Pedra Branca	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de CSAO	9070	6860	\N	3614	t	\N
1351	2026-07-17	Canopus Veículos	Eduardo dos S. Campos	RWW7D96	Willian W. V. Oliveira	Misto	12550	12250	\N	3618	t	\N
1354	2026-07-17	Votorantim	Wesley	RRQ8D06	Willian W. V. Oliveira	Cavaco	50950	22480	\N	\N	f	\N
1355	2026-07-20	Rip	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	Misto	10030	9710	\N	3639	t	\N
1356	2026-07-20	Reuse	Edcarlos P. Macedo	MWI4I17	Willian W. V. Oliveira	Sucata Metálica Ferrosa	9720	5040	\N	\N	f	\N
1357	2026-07-21	Votorantim	Wesley	RRQ8D06	Willian W. V. Oliveira	Cavaco	55110	22480	\N	\N	f	\N
1359	2026-07-21	Intertek	Eduardo dos S. Campos	RWW7D96	Willian W. V. Oliveira	Misto	15520	12240	\N	3716	t	\N
1360	2026-07-21	Aena	Edcarlos P. Macedo	MWI4I17	Willian W. V. Oliveira	Misto	5380	5010	\N	3715	t	\N
1361	2026-07-21	PA PME Gabinete do Comando Geral	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	Misto	10960	10700	\N	3719	t	\N
1362	2026-07-21	Condomínio Nova Vida	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	Misto	10100	9430	\N	3717	t	\N
1364	2026-07-21	Hidral Press	Edcarlos P. Macedo	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5330	5020	\N	3724	t	\N
1365	2026-07-22	Vale - S11D	Francinaldo L. da Silva	PTJ6212	Willian W. V. Oliveira	Plástico	18730	17330	\N	\N	t	\N
1358	2026-07-21	Vale - S11D	Francinaldo L. da Silva	PTJ6212	Willian W. V. Oliveira	Plástico	18830	17430	\N	\N	t	\N
1367	2026-07-22	Sandvik	Andnilson da S. Sarafim	RWW7D96	Willian W. V. Oliveira	Papelão	13680	13520	\N	3739	t	\N
1368	2026-07-22	Sandvik	Andnilson da S. Sarafim	RWW7D96	Willian W. V. Oliveira	Madeira	13520	12950	\N	3739	t	\N
1370	2026-07-22	Cerâmica Carajás	Mateus da S. Araújo	RWZ9B70	Willian W. V. Oliveira	Cavaco	41240	21510	\N	\N	f	\N
1369	2026-07-22	Vale - Mina de Carajás	Olimpio F. de Oliveira	RSF0G51	Willian W. V. Oliveira	Plástico	28740	23620	\N	\N	t	\N
1387	2026-07-27	Canopus Veículos	Andnilson da S. Sarafim	RWW7D96	Willian W. V. Oliveira	Misto	12770	12310	\N	3768	t	\N
1372	2026-07-22	Epiroc	Andnilson da S. Sarafim	RWW7D96	Willian W. V. Oliveira	Papelão	12210	12140	\N	3748	t	\N
1371	2026-07-22	Vale - Mina de Carajás	Francinaldo L. da Silva	PTJ6212	Willian W. V. Oliveira	Plástico	21740	17270	\N	\N	t	\N
1374	2026-07-22	Sandvik	Edcarlos P. Macedo	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5900	4880	\N	3743	t	\N
1376	2026-07-23	Cerâmica Carajás	Wesley	RRQ8D06	Willian W. V. Oliveira	Cavaco	49080	22480	\N	\N	f	\N
1375	2026-07-23	Sucatem	Cassiano	MRH8B52	Willian W. V. Oliveira	Madeira	4910	3360	\N	\N	t	\N
1377	2026-07-23	KGR - Pátio 2	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	Misto	11310	9660	\N	\N	t	\N
1378	2026-07-23	Sotreq - Canaã	Edcarlos P. Macedo	MWI4I17	Willian W. V. Oliveira	Papelão	5700	5440	\N	3756	t	\N
1379	2026-07-23	Sotreq - Canaã	Edcarlos P. Macedo	MWI4I17	Willian W. V. Oliveira	Madeira	5440	4850	\N	3756	t	\N
1381	2026-07-23	Sotreq - Parauapebas	Mateus da S. Araújo	PRZ3D34	Willian W. V. Oliveira	Madeira	15160	13380	\N	3762	t	\N
1380	2026-07-23	IPC	Eduardo	KHD5870	Willian W. V. Oliveira	Big Bag	16790	8260	\N	\N	f	\N
1382	2026-07-23	FLSmidth	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	Madeira	9760	9340	\N	3761	t	\N
1388	2026-07-27	VIX Ambiental	Taylor	PRZ3D34	Willian W. V. Oliveira	Misto de Perigosos	28580	13600	\N	\N	f	CR920
1389	2026-07-27	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico Rígido	20410	19660	\N	\N	t	\N
1391	2026-07-27	Plangecon	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	Madeira	10080	9450	\N	3769	t	\N
1405	2026-07-28	Armac	Edcarlos P. Macedo	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	11480	5510	\N	\N	t	\N
1390	2026-07-27	Plangecon	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	Plástico	10560	10480	\N	3769	t	\N
1392	2026-07-27	Sotreq - Parauapebas	Mateus da S. Araújo	PRZ3D34	Willian W. V. Oliveira	Madeira	15180	13730	\N	\N	t	\N
1393	2026-07-27	Civil Master	Eduardo dos S. Campos	RWW7D96	Willian W. V. Oliveira	Misto	13460	12580	\N	3770	t	\N
1396	2026-07-28	Cerâmica Carajás	Wesley	RRQ8D06	Willian W. V. Oliveira	Cavaco	48320	22480	\N	\N	f	\N
1400	2026-07-28	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico Maleável	22310	20020	\N	\N	t	\N
1394	2026-07-28	Vale - Açaílândia	Olimpio F. de Oliveira	RSF0G51	Willian W. V. Oliveira	Plástico Rígido	26780	23470	\N	\N	t	\N
1397	2026-07-28	Armac	Edcarlos P. Macedo	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	9060	5510	\N	\N	t	\N
1398	2026-07-28	Geosol	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	Misto	11140	10160	\N	3818	t	\N
1399	2026-07-28	Armac	Edcarlos P. Macedo	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	11400	5510	\N	\N	t	\N
1401	2026-07-28	Vale - Mina de Carajás	Cristiano dos R. Silva	RSF0G21	Willian W. V. Oliveira	Plástico Rígido	25280	21090	\N	\N	t	\N
1402	2026-07-28	Condomínio Nova Vida	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	Misto	10250	9430	\N	3813	t	\N
1406	2026-07-28	Frigol	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Cinzas	21330	13510	\N	\N	t	\N
1403	2026-07-28	Geosol	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	7670	7090	\N	3826	t	\N
1407	2026-07-28	Frigol	Rafael da S. Bezerra	JBH0E45	Willian W. V. Oliveira	Plástico	16170	13510	\N	\N	t	\N
1409	2026-07-29	Vale - S11D	Olimpio F. de Oliveira	RSF0G51	Willian W. V. Oliveira	Papelão	30400	23380	\N	\N	t	\N
1408	2026-07-29	Vale - Salobo	Andnilson da S. Sarafim	RWW7D96	Willian W. V. Oliveira	Madeira	14140	12930	\N	\N	t	\N
1410	2026-07-29	Armac	Edcarlos P. Macedo	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	8750	4900	\N	3832	t	\N
1411	2026-07-29	Vale - Mina de Carajás	Cristiano dos R. Silva	RSF0G21	Willian W. V. Oliveira	Papelão	24760	20930	\N	\N	t	\N
1413	2026-07-29	Ômega Service	Edcarlos P. Macedo	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	6230	5360	\N	3842	t	\N
1363	2026-07-21	Corex - Antas Norte	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	8050	6800	\N	3720	t	\N
1415	2026-07-30	Votorantim	Wesley	RRQ8D06	Willian W. V. Oliveira	Cavaco	49210	22480	\N	\N	f	\N
1383	2026-07-23	Corex - Antas Norte	Andnilson da S. Sarafim	RWW7D96	Willian W. V. Oliveira	Misto	13130	12680	\N	3755	t	\N
1385	2026-07-23	Corex - Antas Norte	Andnilson da S. Sarafim	RWW7D96	Willian W. V. Oliveira	Papelão	12680	12580	\N	3755	t	\N
1416	2026-07-30	Vale - Mina de Carajás	Francinaldo L. da Silva	PTJ6212	Willian W. V. Oliveira	Papelão	20010	17530	\N	\N	t	\N
1417	2026-07-30	Sotreq - Canaã	Edcarlos P. Macedo	MWI4I17	Willian W. V. Oliveira	Papelão	6170	5930	\N	4845	t	\N
1418	2026-07-30	Sotreq - Canaã	Edcarlos P. Macedo	MWI4I17	Willian W. V. Oliveira	Plástico	5930	5850	\N	4845	t	\N
1419	2026-07-30	Sotreq - Canaã	Edcarlos P. Macedo	MWI4I17	Willian W. V. Oliveira	Misto	5850	5620	\N	4845	t	\N
1420	2026-07-30	Sotreq - Canaã	Edcarlos P. Macedo	MWI4I17	Willian W. V. Oliveira	Madeira	5620	5020	\N	4845	t	\N
1421	2026-07-31	Vale - Serra Leste	Thiago N. de Araujo	PYO0C47	Willian W. V. Oliveira	Papelão	15360	13930	\N	\N	t	\N
1422	2026-07-31	Vale - Mina de Carajás	Francinaldo L. da Silva	PTJ6212	Willian W. V. Oliveira	Plástico Maleável	19670	17470	\N	\N	t	\N
1423	2026-07-31	Cerâmica Carajás	Wesley	RRQ8D06	Willian W. V. Oliveira	Cavaco	48200	22480	\N	\N	f	\N
1424	2026-07-31	Sotreq - Parauapebas	Andnilson da S. Sarafim	PRZ3D34	Willian W. V. Oliveira	Madeira	15650	13580	\N	\N	t	\N
1425	2026-07-31	Tecnoloc	Edcarlos P. Macedo	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5620	5070	\N	4852	t	\N
1427	2026-07-31	Vale - S11D	Jean M. Pinho	QVW5F45	Willian W. V. Oliveira	Orgânico	45220	21190	\N	\N	t	\N
1426	2026-07-31	Vale - Mina de Carajás	Francinaldo L. da Silva	PTJ6212	Willian W. V. Oliveira	Plástico Rígido	18470	17430	\N	\N	t	\N
1428	2026-08-03	Reuse	Lindon	SZU3B98	Willian W. V. Oliveira	Plástico	16430	14800	\N	\N	f	\N
1429	2026-08-03	Aena	Andnilson da S. Sarafim	MWI4I17	Willian W. V. Oliveira	Misto	5770	5030	\N	4882	t	\N
1430	2026-08-03	Plangecon	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	7300	6840	\N	4885	t	\N
1431	2026-08-04	Geosol	Eduardo dos S. Campos	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	8870	8130	\N	4887	t	\N
1432	2026-08-04	Geosol	Eduardo dos S. Campos	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	8130	5460	\N	4887	t	\N
1434	2026-08-04	Geominas	Andnilson da S. Sarafim	MWI4I17	Willian W. V. Oliveira	Plástico	6170	5960	\N	4893	t	\N
1435	2026-08-04	Geominas	Andnilson da S. Sarafim	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5960	5110	\N	4893	t	\N
1436	2026-08-04	Condomínio Nova Vida	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	Misto	10990	10320	\N	4895	t	\N
1438	2026-08-04	PCP Barbosa	\N	RCX3C88	Willian W. V. Oliveira	Misto	2310	2190	\N	\N	t	\N
1437	2026-08-04	Epiroc	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	Papelão	10320	10240	\N	4894	t	\N
1439	2026-08-04	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico Rígido	22220	20100	\N	\N	t	\N
1440	2026-08-04	Vale - Mina de Carajás	Francinaldo L. da Silva	PTJ6212	Willian W. V. Oliveira	Plástico Rígido	18030	17290	\N	\N	t	\N
1441	2026-08-04	Votorantim	Wesley	RRQ8D06	Willian W. V. Oliveira	Cavaco	51330	22920	\N	\N	f	\N
1442	2026-08-04	Litucera	Mateus da S. Araújo	PRZ3D34	Willian W. V. Oliveira	Misto	25220	13580	\N	\N	f	CR921
1449	2026-08-06	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Papelão	22260	20000	\N	\N	t	\N
1460	2026-08-10	Corex - Antas Norte	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	7590	6810	\N	4966	t	\N
1444	2026-08-05	Vale - S11D	Elenilson L. Santos	UJM9G12	Willian W. V. Oliveira	Plástico	25490	21480	\N	\N	t	\N
1446	2026-08-05	FLSmidth	Edcarlos P. Macedo	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	7110	5540	\N	4920	t	\N
1445	2026-08-05	Foraco	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	Misto	9880	9570	\N	4930	t	\N
1448	2026-08-06	Vale - Mina de Carajás	Francinaldo L. da Silva	PTJ6212	Willian W. V. Oliveira	Plástico Maleável	21550	17250	\N	\N	t	\N
1447	2026-08-06	Votorantim	Wesley	RRQ8D06	Willian W. V. Oliveira	Cavaco	51960	22920	\N	\N	f	\N
1468	2026-08-11	Sotreq - Parauapebas	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de CSAO	11780	6760	\N	4987	t	\N
1456	2026-08-10	SL8 Reciclagem	Luiz J. P. da Silva	KEI6B53	Willian W. V. Oliveira	Plástico	26010	17340	\N	\N	f	PET
1450	2026-08-06	Vale - Serra Leste	Thiago N. de Araujo	PYO0C47	Willian W. V. Oliveira	Plástico Rígido	14340	13390	\N	\N	t	\N
1452	2026-08-06	VIX Ambiental	Mateus da S. Araújo	PRZ3D34	Willian W. V. Oliveira	Misto de Perigosos	26850	13580	\N	\N	f	CR913
1453	2026-08-06	Intertek	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	Misto	11500	9370	\N	4940	t	\N
1451	2026-08-06	Canopus Veículos	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	Misto	9700	9419	\N	4939	t	\N
1454	2026-08-10	Sandvik	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	Papelão	10580	10440	\N	4968	t	\N
1455	2026-08-10	Sandvik	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	Madeira	10440	9890	\N	4968	t	\N
1457	2026-08-10	Sucatem	Cassiano	MRH8B52	Willian W. V. Oliveira	Madeira	4780	3380	\N	\N	t	\N
1458	2026-08-10	Sotreq - Parauapebas	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Madeira	14910	13410	\N	\N	t	\N
1463	2026-08-10	Esco	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	Misto	10150	9760	\N	4971	t	\N
1461	2026-08-10	Tecnogera	Edcarlos P. Macedo	MWI4I17	Willian W. V. Oliveira	Misto	5840	5780	\N	4973	t	\N
1462	2026-08-10	Esco	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	RCC	13400	10150	\N	4971	t	\N
1469	2026-08-11	Cerâmica Carajás	Wesley	RRQ8D06	Willian W. V. Oliveira	Cavaco	50040	22920	\N	\N	f	\N
1459	2026-08-10	SL8 Reciclagem	Luiz J. P. da Silva	KEI6B53	Willian W. V. Oliveira	Plástico	29160	26010	\N	\N	f	Big Bag
1465	2026-08-11	Cerâmica Carajás	Wesley	RRQ8D06	Willian W. V. Oliveira	Cavaco	48250	22920	\N	\N	f	\N
1466	2026-08-11	Vale - Serra Leste	Carlos D. D. Gomes	SNI0G27	Willian W. V. Oliveira	Papelão	14790	14000	\N	\N	t	\N
1467	2026-08-11	Sotreq - Parauapebas	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de CSAO	10880	6760	\N	4987	t	\N
1470	2026-08-11	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Papelão	21520	19800	\N	\N	t	\N
1471	2026-08-11	Condomínio Nova Vida	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	Misto	11320	10570	\N	4989	t	\N
1472	2026-08-11	CKTR	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	Misto	10570	9990	\N	4988	t	\N
1474	2026-08-12	Vale - Mina de Carajás	Francinaldo L. da Silva	PTJ6212	Willian W. V. Oliveira	Papelão	19490	17640	\N	\N	t	\N
1473	2026-08-12	Vale - S11D	Elenilson L. Santos	UJM9G12	Willian W. V. Oliveira	Plástico	25310	22010	\N	\N	t	\N
1443	2026-08-05	Corex - Pedra Branca	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de CSAO	14610	6720	\N	\N	t	\N
1475	2026-08-12	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	21810	19760	\N	\N	t	\N
1476	2026-08-13	Vale - Mina de Carajás	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Sucata Metálica Ferrosa	31460	12940	\N	\N	t	\N
1477	2026-08-13	Votorantim	Wesley	RRQ8D06	Willian W. V. Oliveira	Cavaco	54940	22920	\N	\N	f	\N
1485	2026-08-13	Litucera	Taylor	PRZ3D34	Willian W. V. Oliveira	Misto	29380	13580	\N	\N	f	CR911
1506	2026-08-14	Geosol	Edcarlos P. Macedo	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5410	5000	\N	5040	t	\N
1522	2026-08-18	Corex - Antas Norte	Andnilson da S. Sarafim	RWW7D96	Willian W. V. Oliveira	Misto	13180	12850	\N	5066	t	\N
1478	2026-08-13	Vale - Mina de Carajás	Francinaldo L. da Silva	PTJ6212	Willian W. V. Oliveira	Papelão	20240	17570	\N	\N	t	\N
1481	2026-08-13	Plangecon	Edcarlos P. Macedo	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5710	5210	\N	5005	t	\N
1482	2026-08-13	Sotreq - Canaã	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	Plástico	10610	10500	\N	5007	t	\N
1486	2026-08-13	Sotreq - Canaã	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	Misto	10500	10160	\N	5007	t	\N
1484	2026-08-13	Vale - Mina de Carajás	Francinaldo L. da Silva	PTJ6212	Willian W. V. Oliveira	Plástico	18150	17510	\N	\N	t	\N
1488	2026-08-13	Sotreq - Canaã	Andnilson da S. Sarafim	RWW7D96	Willian W. V. Oliveira	Sucata Metálica Ferrosa	12850	12810	\N	5006	t	\N
1483	2026-08-13	Sotreq - Canaã	Andnilson da S. Sarafim	RWW7D96	Willian W. V. Oliveira	Madeira	13690	12850	\N	5006	t	\N
1487	2026-08-13	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Papelão	21170	19680	\N	\N	t	\N
1489	2026-08-13	VIX Ambiental	Taylor	PRZ3D34	Willian W. V. Oliveira	Misto de Perigosos	26590	13580	\N	\N	f	CR919
1490	2026-08-13	Esco	Andnilson da S. Sarafim	RWW7D96	Willian W. V. Oliveira	RCC	18140	12580	\N	5025	t	\N
1492	2026-08-13	Canopus Veículos	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	Papelão	10250	10100	\N	5023	t	\N
1491	2026-08-13	Vale - S11D	Olimpio F. de Oliveira	RSF0G51	Willian W. V. Oliveira	Papelão	28690	23150	\N	\N	t	\N
1494	2026-08-13	Vale - Salobo	Mateus da S. Araújo	JBH0E45	Willian W. V. Oliveira	Madeira	14400	13880	\N	\N	t	Arara Azul
1493	2026-08-13	Epiroc	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	Papelão	10100	9940	\N	5024	t	\N
1523	2026-08-18	Corex - Antas Norte	Andnilson da S. Sarafim	RWW7D96	Willian W. V. Oliveira	Papelão	12850	12710	\N	5066	t	\N
1498	2026-08-14	FLSmidth	Andnilson da S. Sarafim	RWW7D96	Willian W. V. Oliveira	Misto	13340	12980	\N	5032	t	\N
1499	2026-08-14	FLSmidth	Andnilson da S. Sarafim	RWW7D96	Willian W. V. Oliveira	Papelão	12980	12840	\N	5032	t	\N
1509	2026-08-17	Geominas	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	Misto	9800	9430	\N	5059	t	\N
1507	2026-08-17	SL8 Reciclagem	Luiz J. P. da Silva	KEI6B53	Willian W. V. Oliveira	Plástico	23100	17310	\N	\N	f	Big Bag
1497	2026-08-14	Proluminas	Thalyson	JUQ7J53	Willian W. V. Oliveira	Óleo	10980	10050	\N	\N	f	\N
1479	2026-08-13	Corex - Pedra Branca	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Papelão	9810	8750	\N	5002	t	\N
1500	2026-08-14	Prefeitura de Parauapebas	Rubens	DAJ6H70	Willian W. V. Oliveira	Composto Orgânico	20420	11520	\N	\N	f	\N
1503	2026-08-14	FLSmidth	Andnilson da S. Sarafim	RWW7D96	Willian W. V. Oliveira	Madeira	13430	13090	\N	5032	t	\N
1504	2026-08-14	FLSmidth	Andnilson da S. Sarafim	RWW7D96	Willian W. V. Oliveira	Plástico	13090	13010	\N	5032	t	\N
1505	2026-08-14	Aena	Edcarlos P. Macedo	MWI4I17	Willian W. V. Oliveira	Misto	5680	5060	\N	5031	t	\N
1516	2026-08-18	Ômega Service	Edcarlos P. Macedo	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	6050	5270	\N	5065	t	\N
1517	2026-08-18	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Plástico	20280	19610	\N	\N	t	PET
1508	2026-08-17	SL8 Reciclagem	Luiz J. P. da Silva	KEI6B53	Willian W. V. Oliveira	Plástico	30000	23100	\N	\N	f	Maleável Transparente
1511	2026-08-17	Posto Cidade Jardim	Edcarlos P. Macedo	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	6060	5130	\N	5042	t	\N
1502	2026-08-14	KGR - Pátio 2	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	Misto	11650	9760	\N	5034	t	\N
1519	2026-08-18	Votorantim	Wesley	RRQ8D06	Willian W. V. Oliveira	Cavaco	51660	22920	\N	\N	f	\N
1510	2026-08-17	SL8 Reciclagem	Luiz J. P. da Silva	KEI6B53	Willian W. V. Oliveira	Plástico	33420	30000	\N	\N	f	Maleável Misto
1512	2026-08-18	Cerâmica Carajás	Wesley	RRQ8D06	Willian W. V. Oliveira	Cavaco	50470	22920	\N	\N	f	\N
1513	2026-08-17	Auto Posto Altamira	Edcarlos P. Macedo	MWI4I17	Willian W. V. Oliveira	Misto de CSAO	6820	5040	\N	5044	t	\N
1514	2026-08-18	Epiroc	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	Madeira	10460	10180	\N	5067	t	\N
1515	2026-08-18	Epiroc	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	Plástico	10180	10050	\N	5067	t	\N
1518	2026-08-18	Vale - Mina de Carajás	Cristiano dos R. Silva	RSF0G21	Willian W. V. Oliveira	Plástico	23750	21170	\N	\N	t	Rígido
1520	2026-08-18	Vale - S11D	Francinaldo L. da Silva	PTJ6212	Willian W. V. Oliveira	Big Bag	23100	17310	\N	\N	t	\N
1521	2026-08-18	Condomínio Nova Vida	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	Misto	10060	9360	\N	5068	t	\N
1524	2026-08-18	Armac	Edcarlos P. Macedo	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	4930	4840	\N	5078	t	\N
1525	2026-08-19	Sotreq - Parauapebas	Luciano da S. Menedes	RWT4E53	Willian W. V. Oliveira	Madeira	15790	13500	\N	\N	t	\N
1526	2026-08-19	IPC	Darcio	SDC8E13	Willian W. V. Oliveira	Plástico	15260	11960	\N	\N	f	PP preto
1527	2026-08-19	Sucatem	Cassiano	LXC5167	Willian W. V. Oliveira	Madeira	11260	9690	\N	\N	t	\N
1529	2026-08-19	IPC	Darcio	SDC8E13	Willian W. V. Oliveira	Plástico	18440	15260	\N	\N	f	PP colorido
1531	2026-08-20	Votorantim	Wesley	RRQ8D06	Willian W. V. Oliveira	Cavaco	50780	22920	\N	\N	f	\N
1530	2026-08-19	IPC	Darcio	SDC8E13	Willian W. V. Oliveira	Plástico	20770	18440	\N	\N	f	PEAD
1501	2026-08-14	Prefeitura de Parauapebas	Rubens	DAJ6H70	Willian W. V. Oliveira	Composto Orgânico	19510	11460	\N	\N	f	\N
1480	2026-08-13	Corex - Pedra Branca	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	8750	7310	\N	5002	t	\N
1539	2026-08-20	Corex - Antas Norte	Edcarlos P. Macedo	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	7300	6810	\N	5101	t	\N
1532	2026-08-19	Prefeitura de Curionópolis	Luciano da S. Menedes	RWT4E53	Willian W. V. Oliveira	Composto Orgânico	26520	13450	\N	\N	f	Doação
1533	2026-08-20	Vale - Mina de Carajás	Francinaldo L. da Silva	PTJ6212	Willian W. V. Oliveira	Plástico Maleável	21160	17260	\N	\N	t	\N
1546	2026-08-21	Vale - Mina de Carajás	Thiago N. de Araujo	PYO0C47	Willian W. V. Oliveira	Plástico Rígido	24710	21210	\N	\N	t	\N
1535	2026-08-20	Canopus Veículos	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	Papelão	10710	10620	\N	5099	t	\N
1548	2026-08-21	Vale - Mina de Carajás	Cristiano dos R. Silva	RSF0G21	Willian W. V. Oliveira	Plástico Rígido	23310	20990	\N	\N	t	\N
1536	2026-08-20	Foraco	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	Misto	10620	10080	\N	5106	t	\N
1549	2026-08-21	Esco	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	RCC	12010	9350	\N	5130	t	\N
1550	2026-08-21	Geosol	Edcarlos P. Macedo	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5540	5140	\N	5127	t	\N
1534	2026-08-20	Leopel	Thiago L. F. Leitao	FCB2E53	Willian W. V. Oliveira	Papelão	37840	17770	\N	\N	f	\N
1538	2026-08-20	Geominas	Andnilson da S. Sarafim	RWW7D96	Willian W. V. Oliveira	Madeira	13260	12810	\N	5108	t	\N
1537	2026-08-20	Geominas	Andnilson da S. Sarafim	RWW7D96	Willian W. V. Oliveira	Misto	13350	13260	\N	5108	t	\N
1541	2026-08-20	Reuse	Lindon	SZU3B98	Willian W. V. Oliveira	Plástico	19570	14850	\N	\N	f	\N
1544	2026-08-20	KGR - Base Matriz	Andnilson da S. Sarafim	RWW7D96	Willian W. V. Oliveira	Composto Orgânico	17510	\N	\N	\N	f	Doação
1543	2026-08-20	PA PME Gabinete do Comando Geral	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	Misto	9540	9350	\N	5111	t	\N
1542	2026-08-20	Auto Posto Vale Verde Filial	Rui M. F. Castro	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	7320	5940	\N	5103	t	\N
1540	2026-08-20	VIX Ambiental	Mateus da S. Araújo	JBH0E45	Willian W. V. Oliveira	Misto de Perigosos	27610	13880	\N	\N	f	CR913
1545	2026-08-21	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Papelão	20780	19540	\N	\N	t	\N
1547	2026-08-21	Vale - Mina de Carajás	Francinaldo L. da Silva	PTJ6212	Willian W. V. Oliveira	Big Bag	19590	17240	\N	\N	t	\N
494	2025-10-23	Corex - Pedra Branca	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13770	12560	\N	\N	t	\N
591	2025-11-14	Corex - Pedra Branca	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto de CSAO	17650	\N	\N	10456	t	\N
1097	2026-03-12	Corex - Pedra Branca	Jonathas S. Nunes	RWW7D96	\N	Sucata de Cobre	15410	\N	\N	\N	t	\N
1386	2026-07-23	Corex - Pedra Branca	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de CSAO	7920	7080	\N	3754	t	\N
1373	2026-07-22	Corex - Pedra Branca	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	8890	7200	\N	3740	t	\N
1414	2026-07-29	Corex - Pedra Branca	Rui M. F. Castro	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	9300	7140	\N	3831	t	\N
1496	2026-08-13	Corex - Pedra Branca	Evandro J. de Oliveira	RWZ9B70	Willian W. V. Oliveira	Sucata Metálica Ferrosa	27750	13410	\N	5027	t	\N
1495	2026-08-13	Corex - Pedra Branca	Adalberto M. Ferreira	JBH1I08	Willian W. V. Oliveira	Madeira	18130	16100	\N	5028	t	\N
1528	2026-08-19	Corex - Pedra Branca	Adalberto M. Ferreira	JBH1I08	Willian W. V. Oliveira	Misto	22070	15750	\N	\N	t	\N
104	2025-07-14	Corex - Antas Norte	Mauricio A. Souza	RWW7D96	Willian W. V. Oliveira	Sucata Eletrônica	12890	12320	\N	9817	t	1xCaçamba
162	2025-07-30	Corex - Antas Norte	David N. Muniz	SCA9I45	Willian W. V. Oliveira	Misto de Perigosos	7520	6840	\N	9898	t	\N
470	2025-10-16	Corex - Antas Norte	Rui M. F. Castro	RWW7D96	Willian W. V. Oliveira	Misto	14120	13310	\N	10304	t	\N
1263	2026-04-14	Corex - Antas Norte	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	14200	12980	\N	2522	t	\N
795	2025-12-30	Corex - Antas Norte	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	14100	\N	\N	1171	t	\N
1058	2026-03-04	Corex - Antas Norte	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	14160	13030	\N	1940	t	\N
1109	2026-03-16	Corex - Antas Norte	Jonathas S. Nunes	RWW7D96	Willian W. V. Oliveira	Misto	13540	13000	\N	2102	t	\N
1412	2026-07-29	Corex - Antas Norte	Andnilson da S. Sarafim	RWW7D96	Willian W. V. Oliveira	Misto	13870	13100	\N	3830	t	\N
1464	2026-08-10	Corex - Antas Norte	Andnilson da S. Sarafim	RWW7D96	Willian W. V. Oliveira	Misto	13420	12970	\N	4967	t	\N
1551	2026-08-21	Geosol	Edcarlos P. Macedo	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5140	4870	\N	5129	t	\N
1552	2026-08-21	Civil Master	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	Misto	10690	10070	\N	5132	t	\N
1553	2026-08-21	Sotreq - Parauapebas	Andnilson da S. Sarafim	RWZ9B70	Willian W. V. Oliveira	Madeira	15540	13320	\N	5134	t	\N
1554	2026-08-24	Votorantim	Wesley	RRQ8D06	Willian W. V. Oliveira	Cavaco	54110	22920	\N	\N	f	\N
1555	2026-08-24	Vale - Mina de Carajás	Daniel M. Cardoso	QWB4J56	Willian W. V. Oliveira	Papelão	23230	20070	\N	\N	t	\N
1556	2026-08-24	Foraco	Eduardo dos S. Campos	NSZ4472	Willian W. V. Oliveira	Misto	9860	9410	\N	5139	t	\N
1557	2026-08-24	Foraco	Edcarlos P. Macedo	MWI4I17	Willian W. V. Oliveira	Misto de Perigosos	5940	4850	\N	\N	t	\N
1559	2026-08-24	Foraco	Edcarlos P. Macedo	MWI4I17	Willian W. V. Oliveira	Madeira	5860	5310	\N	\N	t	\N
1558	2026-08-24	Foraco	Edcarlos P. Macedo	MWI4I17	Willian W. V. Oliveira	Borracha Industrial	6370	5860	\N	\N	t	\N
\.


--
-- Data for Name: resíduos; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public."resíduos" (id, nome, classe, "estado_físico", "descrição") FROM stdin;
1	Caixa de Gordura	II A	Líquido	Resíduos provenientes de caixa de gordura
2	Fardo de Papelão	II A	Sólido	Papelão prensado em fardos
6	Madeira	II B	Sólido	Resíduos de Madeira no geral
7	Misto	II	Sólido	Resíduos comuns misturados
8	Óleo	I	Líquido	Óleo proveniente de caixa separadora
11	Plástico	II A	Sólido	Resíduos plásticos em geral
12	Pó de Amostra	II B	Sólido	Pó de amostra proveniente de laboratório
13	Sucata Metálica Ferrosa	II B	Sólido	Sucata Metálica Ferrosa em geral
9	Papelão	II A	Sólido	Resíduos de papelão em geral
14	Pneu	II A	Sólido	Pneus de veículos, utilizados, em geral
15	RCC	II B	Sólido	Resíduos de construção civil, aglomerados de concreto.
16	Misto de CSAO	I	Líquido	Resíduos mistos provenientes de caixa separadora de água e óleo.
17	Cinzas	II	Sólido	Resíduos cinzas em pó.
18	Baterias	I	Sólido	Baterias Automotivas.
20	Borracha Industrial	II A	Sólido	Borrachas industriais como de equipamentos
21	Sucata Eletrônica	II	Sólido	Sucatas de produtos eletrônicos
24	Fardo de Plástico(Big Bag)	II A	Sólido	Plásticos de big bags prensados em fardos
3	Fardo de Plástico(PEAD)	II A	Sólido	Plástico do tipo PEAD prensado em fardos
5	Fardo de Plástico(Rígido)	II A	Sólido	Plástico Rígido prensado em fardos
4	Fardo de Plástico(Pet)	II A	Sólido	Plástico do tipo Pet prensado em fardos
25	Fardo de Plástico(PP)	II A	Sólido	Plásticos do tipo PP(polipropileno) prensados em fardos
26	Fardo de Plástico(Maleável)	II A	Sólido	Plástico maleável prensados em fardos
27	Fardo de Plástico(PS)	II A	Sólido	Plástico PS(Poliestireno) prensados em fardos
28	Orgânico	II A	Sólido	Resíduos orgânicos não perigosos
29	Cavaco	II B	Sólido	Madeira triturada
10	Misto de Perigosos	I	Sólido	Resíduos perígosos em geral
30	Plástico Maleável	II	Sólido	\N
31	Plástico Rígido	II	Sólido	\N
32	Big Bag	II	Sólido	\N
33	Papel e Papelão	II	Sólido	Mistura de papel e papelão
34	Pó de Varrição	II	Sólido	\N
35	Sucata de Cobre	II	Sólido	Sucata de cobre
36	Composto Orgânico	II A	Sólido	Material derivado do processo de compostagem.
37	Sucata de Aluminio	II	Sólido	Sucata de alumínio
\.


--
-- Data for Name: taras; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.taras (id, placa, peso, equipamentos, data) FROM stdin;
1	JBH0E45	13480	CR919	2025-06-17
2	JBH0E45	13070	CR924	2025-06-17
6	RWZ9B70	11610	Gaiola	2025-06-20
7	RWZ9B70	13270	CR924	2025-06-20
8	MWI4I17	4930	sem	2025-06-24
12	RWZ9B70	12890	CR924	2025-06-27
13	JBH0E45	13690	CR917	2025-07-01
14	JBH0E45	13680	CR914	2025-07-01
16	SCA9I45	6770	3 pessoas	2025-07-01
17	JBH0E45	13260	CR924	2025-07-04
18	JBH0E45	12870	CR924	2025-07-09
19	SCA9I45	6650	sem	2025-07-11
20	RWZ9B70	12640	CR924	2025-07-11
9	RWW7D96	12830	2xCaçamba	2025-06-05
10	RWW7D96	12700	2xCaçamba	2025-06-06
11	RWW7D96	13000	2xCaçamba	2025-06-25
21	NSZ4472	9440	1xCaçamba	2025-07-11
23	RWW7D96	12590	1xCaçamba	2025-07-10
22	NSZ4472	10110	2xCaçamba	2025-07-10
24	RWW7D96	12510	1xCaçamba	2025-07-10
25	RWW7D96	12900	2xCaçamba com tampa	2025-07-10
26	SCA9I45	6610	sem	2025-07-09
27	JBH0E45	13350	CR919	2025-07-09
28	RWW7D96	12370	1xCaçamba	2025-07-09
29	NSZ4472	9930	2xCaçamba	2025-07-09
30	MWI4I17	4880	sem	2025-07-15
31	RWW7D96	12300	1xCaçamba	2025-07-14
32	RWW7D96	12330	1xCaçamba	2025-07-14
33	RWW7D96	13240	2xCaçamba	2025-07-15
34	RWW7D96	12370	1xCaçamba	2025-07-15
35	NSZ4472	9360	1xCaçamba	2025-07-15
36	RWZ9B70	13640	CR911	2025-07-16
37	JBH0E45	13240	CR924	2025-07-17
38	RWW7D96	13040	2xCaçamba	2025-07-23
39	NSZ4472	9710	1xCaçamba	2025-07-29
40	NSZ4472	9550	1xCaçamba	2025-07-29
41	JBH0E45	13000	CR924	2025-07-29
42	RWW7D96	12740	2xCaçamba	2025-07-31
43	RWT4E53	22250	2xCaçamba & 1xJulieta	2025-08-25
44	PRZ3D34	21350	2xCaçamba & 1xJulieta	2025-08-13
45	JBH0E45	21060	2xCaçamba & 1xJulieta	2025-08-26
46	JBH0E45	12940	CR936(Orgânico)	2025-09-01
47	RWT4E53	21190	2xCaçamba & 1xJulieta	2025-09-09
48	PRZ3D34	13540	CR931(Orgânico)	2025-09-09
49	JBH0E45	12900	CR936(Orgânico)	2025-09-11
50	JBH0E45	12890	CR937(Orgânico)	2025-09-11
51	RWW7D96	12100	sem	2025-09-11
52	SZJ0E10	12150	1xCaçamba	2025-09-19
53	NSZ4472	9950	2xCaçamba	2025-09-19
54	RWW7D96	12660	1xCaçamba	2025-10-14
55	SCA9I45	6570	?3 pessoas	2025-10-14
56	NSZ4472	10000	2xCaçamba	2025-10-16
57	NSZ4472	9460	1xCaçamba	2025-10-16
58	RWW7D96	13310	2xCaçamba	2025-10-16
59	SCA9I45	6830	?3 pessoas	2025-10-16
60	RWW7D96	12830	1xCaçamba	2025-10-17
61	RWW7D96	12370	1xCaçamba	2025-10-24
62	RWZ9B70	13000	CR924	2025-10-24
63	RWW7D96	12640	2xCaçamba	2025-10-24
64	RWW7D96	12330	1xCaçamba	2025-10-23
65	RWW7D96	12410	1xCaçamba	2025-10-23
66	RWW7D96	13420	2xCaçamba	2025-10-22
67	MWI4I17	5080	2 Passageiros	2025-10-22
68	RWW7D96	13260	2xCaçamba	2025-10-22
69	PEM4D23	13740	CR913	2025-10-22
70	PEM4D23	13350	CR919	2025-10-22
71	QVW5F45	13920	CR924	2025-10-20
72	RWZ9B70	11650	Gaiola Partage	2025-10-17
73	RWT4E53	13190	CR924	2025-10-09
74	PEM4D23	11660	Gaiola Partage	2025-09-30
75	RWZ9B70	12970	CR924	2025-09-17
77	RWT4E53	14070	CR911-Barras+Lona	2025-11-03
76	PEM4D23	13720	CR911-Barras	2025-11-17
78	RWZ9B70	12980	CR924	2025-09-12
79	PEM4D23	13190	CR924	2025-09-04
80	RWZ9B70	13880	CR913-Barras+lona	2025-08-25
81	JBH0E45	13200	CR924	2025-08-19
82	PEM4D23	13230	CR924	2025-08-21
83	TVX4I75	16610	sem	2025-08-27
84	RWT4E53	11790	Gaiola Partage	2025-09-09
85	QVW5F45	13810	N.E.	2025-09-26
86	PRZ3D34	13860	CR920-Barras	2025-11-24
87	PRZ3D34	13750	CR938	2025-11-27
88	PRZ3D34	11910	Gaiola Partage	2025-11-27
89	PEM4D23	13650	CR920	2025-12-02
90	QVW5F45	14240	CR938	2025-12-08
92	PRZ3D34	13760	CR938	2025-12-16
91	PRZ3D34	11860	Gaiola Partage	2025-12-16
93	RWZ9B70	13630	CR928	2025-12-16
94	JBH0E45	11860	Gaiola Partage	2025-12-29
95	JBH0E45	13560	CR938	2025-12-29
96	PRZ3D34	13400	CR938	2026-01-07
97	JBH0E45	13810	CR930	2026-01-15
98	RWZ9B70	11550	Gaiola Partage	2026-01-16
99	RWZ9B70	13510	CR938	2026-01-16
100	RWT4E53	20620	2xCaçamba & 1xJulieta	2026-02-18
101	QVW5F45	12530	Gaiola Partage	2026-02-18
102	RWZ9B70	13400	CR938	2026-02-19
103	RWZ9B70	21510	2xCaçamba & 1xJulieta	2026-02-12
104	RWT4E53	14090	CR928	2026-02-19
105	RWZ9B70	13600	CR938	2026-02-24
106	PRZ3D34	13790	CR914	2026-03-05
107	JBH0E45	13620	N.E.	2026-04-06
108	RWT4E53	13450	CR942	2026-08-19
109	JBH1I08	15750	N.E.	2026-08-19
110	NSZ4472	9410	1xCaçamba	2026-08-24
\.


--
-- Data for Name: tipos_equipamentos; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tipos_equipamentos (id, nome) FROM stdin;
1	Tambor Metálico
2	Tote Bin
3	Caçamba Roll on/off
4	Caçamba Estácionária
\.


--
-- Data for Name: tipos_veículos; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public."tipos_veículos" (id, nome) FROM stdin;
1	Caminhão Baú
2	Caminhão Poliguindaste
4	Caminhão Tanque 1000L
5	Caminhão Lonado
6	Caminhão Prancha
7	Caminhão
8	Caminhão Tanque
3	Caminhão Roll On/Off
9	Caminhão Garra
10	N.E.
\.


--
-- Data for Name: veículos; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public."veículos" (id, placa, tipo, tara, tag, dono) FROM stdin;
2	NSZ4472	Caminhão Poliguindaste	\N	\N	KGR
4	RWW7D96	Caminhão Poliguindaste	\N	\N	KGR
5	MWI4I17	Caminhão Baú	\N	\N	KGR
6	SCA9I45	Caminhão Baú	\N	\N	KGR
10	SDN3C91	Caminhão Lonado	21170	\N	Leopel
8	GYZ7278	Caminhão Prancha	16840	\N	
9	JUQ7J53	Caminhão Tanque 1000L	\N	\N	Tasa
14	JBW1D50	Caminhão	\N	\N	\N
15	AVP9150	Caminhão	\N	\N	\N
16	ESU9B91	Caminhão	\N	\N	\N
19	PWQ9J14	Caminhão Lonado	\N	\N	\N
21	QQZ7F05	Caminhão	\N	\N	\N
22	SZJ0E10	Caminhão Poliguindaste	\N	\N	KGR
24	ETV6H81	Caminhão Tanque	\N	\N	\N
1	JBH0E45	Caminhão Roll On/Off	\N	\N	KGR
7	RWZ9B70	Caminhão Roll On/Off	\N	\N	KGR
11	SZM0B25	Caminhão Roll On/Off	15280	\N	Reuse
13	RWT4E53	Caminhão Roll On/Off	\N	\N	KGR
17	PRZ3D34	Caminhão Roll On/Off	\N	\N	KGR
18	PEM4D23	Caminhão Roll On/Off	\N	\N	KGR
20	TVX4I75	Caminhão Roll On/Off	\N	\N	KGR
25	QWB4J56	Caminhão	\N	\N	Transul
26	PTJ2973	Caminhão	\N	\N	Transul
27	MPY9F29	Caminhão	\N	\N	\N
28	NWC5376	Caminhão	\N	\N	Transul
29	RSF0G21	Caminhão	\N	\N	Transul
30	ATR2722	Caminhão	\N	\N	\N
31	RSF0G51	Caminhão	\N	\N	Transul
32	DPC8B40	Caminhão	\N	\N	\N
33	OLY4G60	Caminhão	\N	\N	\N
34	PYO0C47	Caminhão	\N	\N	Transul
35	NVT6G81	Caminhão	\N	\N	\N
36	PTJ6212	Caminhão	\N	\N	Transul
37	NWD7433	Caminhão	\N	\N	Transul
38	ABT5F88	Caminhão	\N	\N	\N
39	NCM1F61	Caminhão	\N	\N	\N
40	RKX0J35	Caminhão	\N	\N	\N
41	HWY4B60	Caminhão	\N	\N	\N
42	LQV6326	Caminhão	\N	\N	\N
43	FWY1G97	Caminhão	\N	\N	\N
44	RSF0F31	Caminhão	\N	\N	Transul
45	PTJ6771	Caminhão	\N	\N	Transul
46	QMF9J23	Caminhão	\N	\N	\N
47	PTJ4957	Caminhão	\N	\N	Transul
48	SZU3B98	Caminhão	\N	\N	Reuse
12	SZU3D98	Caminhão	15110	\N	Reuse
49	IRJ3E56	Caminhão	\N	\N	\N
50	QJB0C64	Caminhão	\N	\N	\N
51	ARJ3F53	Caminhão	\N	\N	\N
52	SNI0G27	Caminhão	\N	\N	Transul
53	OJK9I55	Caminhão	\N	\N	JF Transportes
54	ISJ7E93	Caminhão	\N	\N	\N
23	QVW5F45	Caminhão Roll On/Off	\N	\N	KGR
55	QVH8F03	Caminhão	\N	\N	\N
56	JBH1I08	Caminhão Garra	\N	\N	KGR
57	AUF7F93	Caminhão	\N	\N	Rodotherm
58	UJM9G12	Caminhão	\N	\N	Transul
59	OON4D23	Caminhão	\N	\N	\N
60	SVX5B88	Caminhão	\N	\N	\N
61	RSF0G28	Caminhão	\N	\N	Transul
62	PSC8H77	Caminhão	\N	\N	\N
63	JJD6G46	Caminhão	\N	\N	\N
64	SFP8G55	Caminhão	\N	\N	\N
65	OTV3J14	Caminhão	\N	\N	\N
66	PRH5F99	Caminhão	\N	\N	\N
67	RRQ8D06	Caminhão	\N	\N	KGR
68	MRH8B52	Caminhão	\N	\N	Sucatem
69	KHD5870	Caminhão	\N	\N	\N
70	IYX1H98	Caminhão	\N	\N	\N
71	JJU6398	Caminhão	\N	\N	\N
72	RCX3C88	Caminhão	\N	\N	\N
73	KEI6B53	Caminhão	\N	\N	\N
74	DAJ6H70	Caminhão	\N	\N	\N
75	SDC8E13	Caminhão	\N	\N	\N
76	LXC5167	Caminhão	\N	\N	Sucatem
77	FCB2E53	Caminhão	\N	\N	\N
\.


--
-- Name: auth_group_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.auth_group_id_seq', 1, false);


--
-- Name: auth_group_permissions_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.auth_group_permissions_id_seq', 1, false);


--
-- Name: auth_permission_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.auth_permission_id_seq', 112, true);


--
-- Name: auth_user_groups_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.auth_user_groups_id_seq', 1, false);


--
-- Name: auth_user_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.auth_user_id_seq', 2, true);


--
-- Name: auth_user_user_permissions_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.auth_user_user_permissions_id_seq', 5, true);


--
-- Name: carga_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.carga_id_seq', 58, true);


--
-- Name: classes_resíduos_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public."classes_resíduos_id_seq"', 5, true);


--
-- Name: django_admin_log_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.django_admin_log_id_seq', 2902, true);


--
-- Name: django_content_type_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.django_content_type_id_seq', 36, true);


--
-- Name: django_migrations_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.django_migrations_id_seq', 27, true);


--
-- Name: empresas_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.empresas_id_seq', 85, true);


--
-- Name: motoristas_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.motoristas_id_seq', 87, true);


--
-- Name: movimentações_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public."movimentações_id_seq"', 46, true);


--
-- Name: pesagens_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.pesagens_id_seq', 1559, true);


--
-- Name: resíduos_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public."resíduos_id_seq"', 37, true);


--
-- Name: taras_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.taras_id_seq', 110, true);


--
-- Name: tipos_equipamentos_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tipos_equipamentos_id_seq', 4, true);


--
-- Name: tipos_veículos_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public."tipos_veículos_id_seq"', 10, true);


--
-- Name: veículos_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public."veículos_id_seq"', 77, true);


--
-- Name: auth_group auth_group_name_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.auth_group
    ADD CONSTRAINT auth_group_name_key UNIQUE (name);


--
-- Name: auth_group_permissions auth_group_permissions_group_id_permission_id_0cd325b0_uniq; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.auth_group_permissions
    ADD CONSTRAINT auth_group_permissions_group_id_permission_id_0cd325b0_uniq UNIQUE (group_id, permission_id);


--
-- Name: auth_group_permissions auth_group_permissions_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.auth_group_permissions
    ADD CONSTRAINT auth_group_permissions_pkey PRIMARY KEY (id);


--
-- Name: auth_group auth_group_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.auth_group
    ADD CONSTRAINT auth_group_pkey PRIMARY KEY (id);


--
-- Name: auth_permission auth_permission_content_type_id_codename_01ab375a_uniq; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.auth_permission
    ADD CONSTRAINT auth_permission_content_type_id_codename_01ab375a_uniq UNIQUE (content_type_id, codename);


--
-- Name: auth_permission auth_permission_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.auth_permission
    ADD CONSTRAINT auth_permission_pkey PRIMARY KEY (id);


--
-- Name: auth_user_groups auth_user_groups_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.auth_user_groups
    ADD CONSTRAINT auth_user_groups_pkey PRIMARY KEY (id);


--
-- Name: auth_user_groups auth_user_groups_user_id_group_id_94350c0c_uniq; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.auth_user_groups
    ADD CONSTRAINT auth_user_groups_user_id_group_id_94350c0c_uniq UNIQUE (user_id, group_id);


--
-- Name: auth_user auth_user_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.auth_user
    ADD CONSTRAINT auth_user_pkey PRIMARY KEY (id);


--
-- Name: auth_user_user_permissions auth_user_user_permissions_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.auth_user_user_permissions
    ADD CONSTRAINT auth_user_user_permissions_pkey PRIMARY KEY (id);


--
-- Name: auth_user_user_permissions auth_user_user_permissions_user_id_permission_id_14a6b632_uniq; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.auth_user_user_permissions
    ADD CONSTRAINT auth_user_user_permissions_user_id_permission_id_14a6b632_uniq UNIQUE (user_id, permission_id);


--
-- Name: auth_user auth_user_username_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.auth_user
    ADD CONSTRAINT auth_user_username_key UNIQUE (username);


--
-- Name: cargas carga_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.cargas
    ADD CONSTRAINT carga_pkey PRIMARY KEY (id);


--
-- Name: cargas cargas_pesagem_id_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.cargas
    ADD CONSTRAINT cargas_pesagem_id_key UNIQUE (pesagem_id);


--
-- Name: classes_resíduos classes_resíduos_classe_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."classes_resíduos"
    ADD CONSTRAINT "classes_resíduos_classe_key" UNIQUE (classe);


--
-- Name: classes_resíduos classes_resíduos_descrição_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."classes_resíduos"
    ADD CONSTRAINT "classes_resíduos_descrição_key" UNIQUE ("descrição");


--
-- Name: classes_resíduos classes_resíduos_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."classes_resíduos"
    ADD CONSTRAINT "classes_resíduos_pkey" PRIMARY KEY (id);


--
-- Name: django_admin_log django_admin_log_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.django_admin_log
    ADD CONSTRAINT django_admin_log_pkey PRIMARY KEY (id);


--
-- Name: django_content_type django_content_type_app_label_model_76bd3d3b_uniq; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.django_content_type
    ADD CONSTRAINT django_content_type_app_label_model_76bd3d3b_uniq UNIQUE (app_label, model);


--
-- Name: django_content_type django_content_type_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.django_content_type
    ADD CONSTRAINT django_content_type_pkey PRIMARY KEY (id);


--
-- Name: django_migrations django_migrations_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.django_migrations
    ADD CONSTRAINT django_migrations_pkey PRIMARY KEY (id);


--
-- Name: django_session django_session_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.django_session
    ADD CONSTRAINT django_session_pkey PRIMARY KEY (session_key);


--
-- Name: empresas empresas_nome_fantasia_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.empresas
    ADD CONSTRAINT empresas_nome_fantasia_key UNIQUE (nome_fantasia);


--
-- Name: empresas empresas_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.empresas
    ADD CONSTRAINT empresas_pkey PRIMARY KEY (id);


--
-- Name: motoristas motoristas_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.motoristas
    ADD CONSTRAINT motoristas_pkey PRIMARY KEY (id);


--
-- Name: movimentações movimentações_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."movimentações"
    ADD CONSTRAINT "movimentações_pkey" PRIMARY KEY (id);


--
-- Name: pesagens pesagens_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.pesagens
    ADD CONSTRAINT pesagens_pkey PRIMARY KEY (id);


--
-- Name: resíduos resíduos_descrição_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."resíduos"
    ADD CONSTRAINT "resíduos_descrição_key" UNIQUE ("descrição");


--
-- Name: resíduos resíduos_nome_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."resíduos"
    ADD CONSTRAINT "resíduos_nome_key" UNIQUE (nome);


--
-- Name: resíduos resíduos_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."resíduos"
    ADD CONSTRAINT "resíduos_pkey" PRIMARY KEY (id);


--
-- Name: taras taras_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.taras
    ADD CONSTRAINT taras_pkey PRIMARY KEY (id);


--
-- Name: tipos_equipamentos tipos_equipamentos_nome_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.tipos_equipamentos
    ADD CONSTRAINT tipos_equipamentos_nome_key UNIQUE (nome);


--
-- Name: tipos_equipamentos tipos_equipamentos_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.tipos_equipamentos
    ADD CONSTRAINT tipos_equipamentos_pkey PRIMARY KEY (id);


--
-- Name: tipos_veículos tipos_veículos_nome_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."tipos_veículos"
    ADD CONSTRAINT "tipos_veículos_nome_key" UNIQUE (nome);


--
-- Name: tipos_veículos tipos_veículos_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."tipos_veículos"
    ADD CONSTRAINT "tipos_veículos_pkey" PRIMARY KEY (id);


--
-- Name: motoristas unique_abrev; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.motoristas
    ADD CONSTRAINT unique_abrev UNIQUE ("abreviação");


--
-- Name: taras unique_combinação; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.taras
    ADD CONSTRAINT "unique_combinação" UNIQUE (placa, peso, equipamentos, data);


--
-- Name: motoristas unique_nome; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.motoristas
    ADD CONSTRAINT unique_nome UNIQUE (nome);


--
-- Name: veículos unique_placa; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."veículos"
    ADD CONSTRAINT unique_placa UNIQUE (placa);


--
-- Name: veículos veículos_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."veículos"
    ADD CONSTRAINT "veículos_pkey" PRIMARY KEY (id);


--
-- Name: auth_group_name_a6ea08ec_like; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX auth_group_name_a6ea08ec_like ON public.auth_group USING btree (name varchar_pattern_ops);


--
-- Name: auth_group_permissions_group_id_b120cbf9; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX auth_group_permissions_group_id_b120cbf9 ON public.auth_group_permissions USING btree (group_id);


--
-- Name: auth_group_permissions_permission_id_84c5c92e; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX auth_group_permissions_permission_id_84c5c92e ON public.auth_group_permissions USING btree (permission_id);


--
-- Name: auth_permission_content_type_id_2f476e4b; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX auth_permission_content_type_id_2f476e4b ON public.auth_permission USING btree (content_type_id);


--
-- Name: auth_user_groups_group_id_97559544; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX auth_user_groups_group_id_97559544 ON public.auth_user_groups USING btree (group_id);


--
-- Name: auth_user_groups_user_id_6a12ed8b; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX auth_user_groups_user_id_6a12ed8b ON public.auth_user_groups USING btree (user_id);


--
-- Name: auth_user_user_permissions_permission_id_1fbb5f2c; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX auth_user_user_permissions_permission_id_1fbb5f2c ON public.auth_user_user_permissions USING btree (permission_id);


--
-- Name: auth_user_user_permissions_user_id_a95ead1b; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX auth_user_user_permissions_user_id_a95ead1b ON public.auth_user_user_permissions USING btree (user_id);


--
-- Name: auth_user_username_6821ab7c_like; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX auth_user_username_6821ab7c_like ON public.auth_user USING btree (username varchar_pattern_ops);


--
-- Name: django_admin_log_content_type_id_c4bce8eb; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX django_admin_log_content_type_id_c4bce8eb ON public.django_admin_log USING btree (content_type_id);


--
-- Name: django_admin_log_user_id_c564eba6; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX django_admin_log_user_id_c564eba6 ON public.django_admin_log USING btree (user_id);


--
-- Name: django_session_expire_date_a5c62663; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX django_session_expire_date_a5c62663 ON public.django_session USING btree (expire_date);


--
-- Name: django_session_session_key_c0390e0f_like; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX django_session_session_key_c0390e0f_like ON public.django_session USING btree (session_key varchar_pattern_ops);


--
-- Name: cargas preencher_dados_de_pesagem; Type: TRIGGER; Schema: public; Owner: postgres
--

CREATE TRIGGER preencher_dados_de_pesagem BEFORE INSERT OR UPDATE ON public.cargas FOR EACH ROW EXECUTE FUNCTION public.preencher_campos_com_pesagem();


--
-- Name: auth_group_permissions auth_group_permissio_permission_id_84c5c92e_fk_auth_perm; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.auth_group_permissions
    ADD CONSTRAINT auth_group_permissio_permission_id_84c5c92e_fk_auth_perm FOREIGN KEY (permission_id) REFERENCES public.auth_permission(id) DEFERRABLE INITIALLY DEFERRED;


--
-- Name: auth_group_permissions auth_group_permissions_group_id_b120cbf9_fk_auth_group_id; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.auth_group_permissions
    ADD CONSTRAINT auth_group_permissions_group_id_b120cbf9_fk_auth_group_id FOREIGN KEY (group_id) REFERENCES public.auth_group(id) DEFERRABLE INITIALLY DEFERRED;


--
-- Name: auth_permission auth_permission_content_type_id_2f476e4b_fk_django_co; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.auth_permission
    ADD CONSTRAINT auth_permission_content_type_id_2f476e4b_fk_django_co FOREIGN KEY (content_type_id) REFERENCES public.django_content_type(id) DEFERRABLE INITIALLY DEFERRED;


--
-- Name: auth_user_groups auth_user_groups_group_id_97559544_fk_auth_group_id; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.auth_user_groups
    ADD CONSTRAINT auth_user_groups_group_id_97559544_fk_auth_group_id FOREIGN KEY (group_id) REFERENCES public.auth_group(id) DEFERRABLE INITIALLY DEFERRED;


--
-- Name: auth_user_groups auth_user_groups_user_id_6a12ed8b_fk_auth_user_id; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.auth_user_groups
    ADD CONSTRAINT auth_user_groups_user_id_6a12ed8b_fk_auth_user_id FOREIGN KEY (user_id) REFERENCES public.auth_user(id) DEFERRABLE INITIALLY DEFERRED;


--
-- Name: auth_user_user_permissions auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.auth_user_user_permissions
    ADD CONSTRAINT auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm FOREIGN KEY (permission_id) REFERENCES public.auth_permission(id) DEFERRABLE INITIALLY DEFERRED;


--
-- Name: auth_user_user_permissions auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.auth_user_user_permissions
    ADD CONSTRAINT auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id FOREIGN KEY (user_id) REFERENCES public.auth_user(id) DEFERRABLE INITIALLY DEFERRED;


--
-- Name: django_admin_log django_admin_log_content_type_id_c4bce8eb_fk_django_co; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.django_admin_log
    ADD CONSTRAINT django_admin_log_content_type_id_c4bce8eb_fk_django_co FOREIGN KEY (content_type_id) REFERENCES public.django_content_type(id) DEFERRABLE INITIALLY DEFERRED;


--
-- Name: django_admin_log django_admin_log_user_id_c564eba6_fk_auth_user_id; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.django_admin_log
    ADD CONSTRAINT django_admin_log_user_id_c564eba6_fk_auth_user_id FOREIGN KEY (user_id) REFERENCES public.auth_user(id) DEFERRABLE INITIALLY DEFERRED;


--
-- Name: cargas fk_carga_destino; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.cargas
    ADD CONSTRAINT fk_carga_destino FOREIGN KEY (destino) REFERENCES public.empresas(nome_fantasia) ON UPDATE CASCADE;


--
-- Name: cargas fk_carga_equipamento; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.cargas
    ADD CONSTRAINT fk_carga_equipamento FOREIGN KEY (equipamento) REFERENCES public.tipos_equipamentos(nome) ON UPDATE CASCADE;


--
-- Name: cargas fk_carga_movimentação_id; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.cargas
    ADD CONSTRAINT "fk_carga_movimentação_id" FOREIGN KEY ("movimentação_id") REFERENCES public."movimentações"(id);


--
-- Name: cargas fk_carga_pesagem_id; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.cargas
    ADD CONSTRAINT fk_carga_pesagem_id FOREIGN KEY (pesagem_id) REFERENCES public.pesagens(id);


--
-- Name: cargas fk_carga_resíduo; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.cargas
    ADD CONSTRAINT "fk_carga_resíduo" FOREIGN KEY ("resíduo") REFERENCES public."resíduos"(nome) ON UPDATE CASCADE;


--
-- Name: movimentações fk_movimentação_motorista; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."movimentações"
    ADD CONSTRAINT "fk_movimentação_motorista" FOREIGN KEY (motorista) REFERENCES public.motoristas("abreviação") ON UPDATE CASCADE;


--
-- Name: movimentações fk_movimentação_origem; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."movimentações"
    ADD CONSTRAINT "fk_movimentação_origem" FOREIGN KEY (origem) REFERENCES public.empresas(nome_fantasia) ON UPDATE CASCADE;


--
-- Name: movimentações fk_movimentação_placa; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."movimentações"
    ADD CONSTRAINT "fk_movimentação_placa" FOREIGN KEY (placa) REFERENCES public."veículos"(placa) ON UPDATE CASCADE;


--
-- Name: movimentações fk_movimentação_tranporte; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."movimentações"
    ADD CONSTRAINT "fk_movimentação_tranporte" FOREIGN KEY (transporte) REFERENCES public.empresas(nome_fantasia) ON UPDATE CASCADE;


--
-- Name: pesagens fk_pesagem_cliente; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.pesagens
    ADD CONSTRAINT fk_pesagem_cliente FOREIGN KEY (cliente) REFERENCES public.empresas(nome_fantasia) ON UPDATE CASCADE;


--
-- Name: pesagens fk_pesagem_motorista; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.pesagens
    ADD CONSTRAINT fk_pesagem_motorista FOREIGN KEY (motorista) REFERENCES public.motoristas("abreviação") ON UPDATE CASCADE;


--
-- Name: pesagens fk_pesagem_placa; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.pesagens
    ADD CONSTRAINT fk_pesagem_placa FOREIGN KEY (placa) REFERENCES public."veículos"(placa) ON UPDATE CASCADE;


--
-- Name: pesagens fk_pesagem_resíduo; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.pesagens
    ADD CONSTRAINT "fk_pesagem_resíduo" FOREIGN KEY ("resíduo") REFERENCES public."resíduos"(nome) ON UPDATE CASCADE;


--
-- Name: resíduos fk_resíduo_classe; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."resíduos"
    ADD CONSTRAINT "fk_resíduo_classe" FOREIGN KEY (classe) REFERENCES public."classes_resíduos"(classe) ON UPDATE CASCADE;


--
-- Name: taras fk_tara_placa; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.taras
    ADD CONSTRAINT fk_tara_placa FOREIGN KEY (placa) REFERENCES public."veículos"(placa) ON UPDATE CASCADE;


--
-- Name: veículos fk_veículo_tipo; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."veículos"
    ADD CONSTRAINT "fk_veículo_tipo" FOREIGN KEY (tipo) REFERENCES public."tipos_veículos"(nome) ON UPDATE CASCADE;


--
-- PostgreSQL database dump complete
--

