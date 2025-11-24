"""
Database Optimization
Optimizes database performance for maximum quality processing.
"""

from __future__ import annotations

from typing import Dict, List, Optional
import psycopg2
from psycopg2 import pool
import logging

logger = logging.getLogger(__name__)


class DatabaseOptimizer:
    """
    Database optimization and connection management.
    """
    
    def __init__(
        self,
        connection_string: str,
        min_connections: int = 5,
        max_connections: int = 20,
    ):
        self.connection_string = connection_string
        self.connection_pool = psycopg2.pool.ThreadedConnectionPool(
            min_connections,
            max_connections,
            connection_string,
        )
    
    def create_indexes(self):
        """Create optimized indexes."""
        indexes = [
            "CREATE INDEX IF NOT EXISTS idx_processing_timestamp ON processing_jobs(created_at)",
            "CREATE INDEX IF NOT EXISTS idx_processing_status ON processing_jobs(status)",
            "CREATE INDEX IF NOT EXISTS idx_quality_score ON processing_results(quality_score)",
            "CREATE INDEX IF NOT EXISTS idx_user_id ON processing_jobs(user_id)",
        ]
        
        conn = self.connection_pool.getconn()
        try:
            cur = conn.cursor()
            for index_sql in indexes:
                cur.execute(index_sql)
            conn.commit()
            cur.close()
        finally:
            self.connection_pool.putconn(conn)
    
    def optimize_queries(self):
        """Optimize common queries."""
        # Analyze tables
        conn = self.connection_pool.getconn()
        try:
            cur = conn.cursor()
            cur.execute("ANALYZE processing_jobs")
            cur.execute("ANALYZE processing_results")
            conn.commit()
            cur.close()
        finally:
            self.connection_pool.putconn(conn)
    
    def get_connection(self):
        """Get connection from pool."""
        return self.connection_pool.getconn()
    
    def return_connection(self, conn):
        """Return connection to pool."""
        self.connection_pool.putconn(conn)

