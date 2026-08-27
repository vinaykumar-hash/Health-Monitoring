from sqlalchemy.orm import Session
from app.models.report import ReportMeasurement
import uuid


class TrendAgent:
    """Real Trend Agent: queries historical measurements and detects clinically significant trends."""

    SIGNIFICANCE_THRESHOLD = 0.10  # 10% change is considered significant

    def analyze(self, db: Session, patient_id: uuid.UUID, current_measurements: list[dict]) -> dict:
        """
        Compare current measurements against historical data for the same patient.

        Args:
            db: SQLAlchemy session.
            patient_id: The patient's UUID.
            current_measurements: list of dicts with 'name' and 'value'.

        Returns:
            dict with trends list and significant_changes list.
        """
        trends = []
        significant_changes = []

        for m in current_measurements:
            name = m.get("name", "")
            current_value = m.get("value")
            if current_value is None:
                continue
            try:
                current_value = float(current_value)
            except (ValueError, TypeError):
                continue

            # Query historical measurements for this patient and measurement name
            historical = (
                db.query(ReportMeasurement)
                .join(ReportMeasurement.report)
                .filter(
                    ReportMeasurement.name == name,
                    ReportMeasurement.report.has(patient_id=patient_id),
                )
                .order_by(ReportMeasurement.id.desc())
                .limit(10)
                .all()
            )

            if not historical:
                trends.append({
                    "measurement": name,
                    "current_value": current_value,
                    "previous_value": None,
                    "pct_change": None,
                    "direction": "new",
                    "is_significant": False,
                    "history": [],
                })
                continue

            # Build history
            history_values = [{"value": h.value, "report_id": str(h.report_id)} for h in historical]
            previous_value = historical[0].value

            if previous_value and previous_value != 0:
                pct_change = (current_value - previous_value) / abs(previous_value)
            else:
                pct_change = 0.0

            if pct_change > 0.01:
                direction = "rising"
            elif pct_change < -0.01:
                direction = "falling"
            else:
                direction = "stable"

            is_significant = abs(pct_change) >= self.SIGNIFICANCE_THRESHOLD

            trend_entry = {
                "measurement": name,
                "current_value": current_value,
                "previous_value": previous_value,
                "pct_change": round(pct_change * 100, 2),
                "direction": direction,
                "is_significant": is_significant,
                "history": history_values[:5],
            }
            trends.append(trend_entry)

            if is_significant:
                change_desc = f"{name}: {'increased' if direction == 'rising' else 'decreased'} by {abs(round(pct_change * 100, 1))}% (from {previous_value} to {current_value})"
                significant_changes.append({
                    "measurement": name,
                    "description": change_desc,
                    "direction": direction,
                    "pct_change": round(pct_change * 100, 2),
                })

        return {
            "trends": trends,
            "significant_changes": significant_changes,
            "total_tracked": len(trends),
            "significant_count": len(significant_changes),
            "summary": self._generate_summary(significant_changes),
        }

    def _generate_summary(self, significant_changes: list) -> str:
        if not significant_changes:
            return "No significant changes compared to previous results."

        rising = [s for s in significant_changes if s["direction"] == "rising"]
        falling = [s for s in significant_changes if s["direction"] == "falling"]

        parts = []
        if rising:
            names = ", ".join(s["measurement"] for s in rising)
            parts.append(f"Significant increases in: {names}")
        if falling:
            names = ", ".join(s["measurement"] for s in falling)
            parts.append(f"Significant decreases in: {names}")

        return ". ".join(parts) + ". Clinical correlation recommended."


# Singleton
trend_agent = TrendAgent()
