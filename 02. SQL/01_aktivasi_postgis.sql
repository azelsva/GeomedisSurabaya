-- =============================================================================
-- 01_aktivasi_postgis.sql
-- Aktivasi ekstensi PostGIS dan pgRouting pada database geomedis_surabaya
-- =============================================================================

CREATE EXTENSION IF NOT EXISTS postgis;
CREATE EXTENSION IF NOT EXISTS pgrouting;

-- Verifikasi versi terpasang
SELECT PostGIS_Full_Version();
SELECT pgr_version();
