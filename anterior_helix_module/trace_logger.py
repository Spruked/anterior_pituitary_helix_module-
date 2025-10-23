"""
Trace logger for recording reasoning traces and symbolic operations.
"""

import json
import logging
from datetime import datetime
from typing import Dict, Any, List
from pathlib import Path

class TraceLogger:
    """
    Logs reasoning traces for analysis and feedback integration.
    """
    def __init__(self, log_file: str = "reasoning_traces.log", json_log_file: str = "traces.json"):
        self.log_file = Path(log_file)
        self.json_log_file = Path(json_log_file)
        self.traces: List[Dict[str, Any]] = []

        # Setup logging
        logging.basicConfig(
            filename=self.log_file,
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s'
        )
        self.logger = logging.getLogger(__name__)

    def log_reasoning_step(self, step_type: str, inputs: Dict[str, Any], outputs: Dict[str, Any], metadata: Dict[str, Any] = None):
        """Log a reasoning step."""
        trace_entry = {
            "timestamp": datetime.now().isoformat(),
            "step_type": step_type,
            "inputs": inputs,
            "outputs": outputs,
            "metadata": metadata or {}
        }

        self.traces.append(trace_entry)

        # Log to text file
        self.logger.info(f"Step: {step_type} | Inputs: {inputs} | Outputs: {outputs}")

        # Save to JSON periodically (every 10 traces)
        if len(self.traces) % 10 == 0:
            self._save_traces()

    def log_violation(self, violation_type: str, details: Dict[str, Any]):
        """Log a principle violation."""
        self.log_reasoning_step(
            "violation",
            {},
            {"violation_type": violation_type, "details": details},
            {"severity": "high"}
        )

    def log_decision(self, decision: str, confidence: float, reasoning: Dict[str, Any]):
        """Log a decision made."""
        self.log_reasoning_step(
            "decision",
            reasoning.get("inputs", {}),
            {"decision": decision, "confidence": confidence},
            {"reasoning": reasoning}
        )

    def get_recent_traces(self, limit: int = 50) -> List[Dict[str, Any]]:
        """Get recent traces."""
        return self.traces[-limit:]

    def _save_traces(self):
        """Save traces to JSON file."""
        try:
            with open(self.json_log_file, 'w', encoding='utf-8') as f:
                json.dump(self.traces, f, indent=2, ensure_ascii=False)
        except Exception as e:
            self.logger.error(f"Failed to save traces: {e}")

    def load_traces(self) -> List[Dict[str, Any]]:
        """Load traces from JSON file."""
        if self.json_log_file.exists():
            try:
                with open(self.json_log_file, 'r', encoding='utf-8') as f:
                    self.traces = json.load(f)
                    return self.traces
            except Exception as e:
                self.logger.error(f"Failed to load traces: {e}")
        return []