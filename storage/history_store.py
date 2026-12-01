
import json
import sqlite3

from pathlib import Path
from datetime import datetime, timezone

from config import DATABASE_PATH


class HistoryStore:

    def __init__(self, db_path=DATABASE_PATH):

        self.db_path = Path(db_path)

        self.db_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        self.initialize_database()

    def connect(self):

        connection = sqlite3.connect(
            str(self.db_path),
            timeout=10
        )

        connection.row_factory = sqlite3.Row

        return connection

    def initialize_database(self):

        connection = self.connect()

        try:

            connection.execute("""
                CREATE TABLE IF NOT EXISTS execution_history (

                    id INTEGER PRIMARY KEY AUTOINCREMENT,

                    timestamp TEXT NOT NULL,

                    complexity TEXT NOT NULL,

                    complexity_score INTEGER,

                    initial_model TEXT,

                    final_model TEXT,

                    status TEXT,

                    confidence REAL,

                    accepted INTEGER,

                    total_tokens INTEGER,

                    latency_ms REAL,

                    escalation_count INTEGER,

                    refinement_count INTEGER,

                    initial_nodes INTEGER,

                    final_nodes INTEGER,

                    executed_nodes INTEGER,

                    needs_retrieval INTEGER,

                    needs_calculator INTEGER,

                    high_risk INTEGER,

                    budget_utilization REAL,

                    budget_exceeded INTEGER,

                    usage_unknown INTEGER,

                    model_calls INTEGER,

                    termination_reason TEXT,

                    execution_details TEXT
                )
            """)

            connection.execute("""
                CREATE INDEX IF NOT EXISTS
                idx_history_complexity
                ON execution_history(complexity)
            """)

            connection.execute("""
                CREATE INDEX IF NOT EXISTS
                idx_history_model
                ON execution_history(initial_model)
            """)

            connection.commit()

        finally:

            connection.close()

    def save_execution(self, result):

        estimation = result["estimation"]

        execution = result["execution"]

        budget = execution.get("budget", {})

        initial_model = next(
            (
                node["model"]
                for _, node in
                result["initial_graph"].nodes(data=True)
                if node.get("type") == "model"
            ),
            None
        )

        accepted = execution.get("accepted")

        if accepted is not None:

            accepted = int(accepted)

        # Store performance metadata without storing
        # raw user queries or generated answers.

        details = {
            "confidence_history": [
                {
                    "model": item.get("model"),
                    "confidence": item.get("confidence"),
                    "accepted": item.get("accepted")
                }
                for item in execution.get(
                    "confidence_history", []
                )
            ],
            "escalation_history": execution.get(
                "escalation_history", []
            ),
            "refinement_history": execution.get(
                "refinement_history", []
            ),
            "model_usage": [
                {
                    "model": call.get("model"),
                    "role": call.get("role"),
                    "total_tokens": call.get(
                        "total_tokens"
                    ),
                    "latency_ms": call.get(
                        "latency_ms"
                    )
                }
                for call in execution.get(
                    "model_calls", []
                )
            ]
        }

        values = {
            "timestamp": datetime.now(
                timezone.utc
            ).isoformat(),

            "complexity": estimation["complexity"],

            "complexity_score": estimation["score"],

            "initial_model": initial_model,

            "final_model": execution.get(
                "final_model"
            ),

            "status": execution["status"],

            "confidence": execution.get(
                "confidence"
            ),

            "accepted": accepted,

            "total_tokens": execution.get(
                "total_tokens", 0
            ),

            "latency_ms": result.get(
                "total_latency_ms", 0
            ),

            "escalation_count": execution.get(
                "escalation_count", 0
            ),

            "refinement_count": execution.get(
                "refinement_count", 0
            ),

            "initial_nodes": execution.get(
                "planned_nodes", 0
            ),

            "final_nodes": execution.get(
                "final_graph_nodes", 0
            ),

            "executed_nodes": execution.get(
                "executed_nodes", 0
            ),

            "needs_retrieval": int(
                estimation.get(
                    "needs_retrieval", False
                )
            ),

            "needs_calculator": int(
                estimation.get(
                    "needs_calculator", False
                )
            ),

            "high_risk": int(
                estimation.get("high_risk", False)
            ),

            "budget_utilization": budget.get(
                "budget_utilization", 0
            ),

            "budget_exceeded": int(
                budget.get("budget_exceeded", False)
            ),

            "usage_unknown": int(
                budget.get("usage_unknown", False)
            ),

            "model_calls": budget.get(
                "model_calls",
                len(execution.get("model_calls", []))
            ),

            "termination_reason": execution.get(
                "termination_reason"
            ),

            "execution_details": json.dumps(
                details,
                ensure_ascii=False
            )
        }

        columns = ", ".join(values.keys())

        placeholders = ", ".join(
            f":{key}" for key in values
        )

        connection = self.connect()

        try:

            cursor = connection.execute(
                f"""
                INSERT INTO execution_history
                ({columns})
                VALUES ({placeholders})
                """,
                values
            )

            connection.commit()

            return cursor.lastrowid

        finally:

            connection.close()

    def get_recent_history(self, limit=50):

        connection = self.connect()

        try:

            rows = connection.execute("""
                SELECT *
                FROM execution_history
                ORDER BY id DESC
                LIMIT ?
            """, (max(1, int(limit)),)).fetchall()

            return [dict(row) for row in rows]

        finally:

            connection.close()

    def get_statistics(self):

        connection = self.connect()

        try:

            row = connection.execute("""
                SELECT

                    COUNT(*) AS total_executions,

                    COALESCE(SUM(
                        CASE WHEN status = 'completed'
                        THEN 1 ELSE 0 END
                    ), 0) AS completed_executions,

                    COALESCE(SUM(
                        CASE WHEN status = 'failed'
                        THEN 1 ELSE 0 END
                    ), 0) AS failed_executions,

                    COALESCE(SUM(
                        CASE WHEN status = 'unverified'
                        THEN 1 ELSE 0 END
                    ), 0) AS unverified_executions,

                    COALESCE(SUM(
                        CASE WHEN status = 'budget_exhausted'
                        THEN 1 ELSE 0 END
                    ), 0) AS budget_exhausted_executions,

                    AVG(latency_ms) AS average_latency_ms,

                    AVG(confidence) AS average_confidence,

                    COALESCE(SUM(total_tokens), 0)
                        AS total_tokens,

                    COALESCE(SUM(escalation_count), 0)
                        AS total_escalations,

                    COALESCE(SUM(refinement_count), 0)
                        AS total_refinements

                FROM execution_history
            """).fetchone()

            return dict(row)

        finally:

            connection.close()

    def get_model_statistics(self):

        connection = self.connect()

        try:

            rows = connection.execute("""
                SELECT

                    initial_model,

                    complexity,

                    COUNT(*) AS executions,

                    AVG(latency_ms)
                        AS average_latency_ms,

                    AVG(total_tokens)
                        AS average_tokens,

                    AVG(confidence)
                        AS average_confidence,

                    AVG(accepted)
                        AS verified_acceptance_rate,

                    COUNT(accepted)
                        AS evaluated_executions,

                    AVG(
                        CASE WHEN status = 'completed'
                        THEN 1.0 ELSE 0.0 END
                    ) AS completion_rate,

                    AVG(
                        CASE WHEN escalation_count > 0
                        THEN 1.0 ELSE 0.0 END
                    ) AS escalation_rate

                FROM execution_history

                WHERE initial_model IS NOT NULL

                GROUP BY initial_model, complexity

                ORDER BY complexity, initial_model
            """).fetchall()

            return [dict(row) for row in rows]

        finally:

            connection.close()
