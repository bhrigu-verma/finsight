-- FinSight India — Database Initialization
-- This runs on first container start

-- Enable extensions
CREATE EXTENSION IF NOT EXISTS timescaledb CASCADE;
CREATE EXTENSION IF NOT EXISTS "pgcrypto";
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Create schemas
CREATE SCHEMA IF NOT EXISTS market;
CREATE SCHEMA IF NOT EXISTS analytics;

-- Grant permissions
GRANT ALL ON SCHEMA public TO finsight;
GRANT ALL ON SCHEMA market TO finsight;
GRANT ALL ON SCHEMA analytics TO finsight;

-- Log successful init
DO $$
BEGIN
    RAISE NOTICE 'FinSight database initialized successfully with TimescaleDB';
END
$$;
