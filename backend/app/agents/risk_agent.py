class RiskAgent:
    """Real Risk Agent: combines findings from all agents using a weighted risk matrix."""

    RISK_WEIGHTS = {
        "critical_lab": 0.35,
        "abnormal_lab": 0.10,
        "abnormal_ecg": 0.25,
        "significant_trend_worsening": 0.15,
        "ml_risk": 0.15,
    }

    def assess(self, lab_findings: dict, ecg_findings: dict, trend_findings: dict) -> dict:
        """
        Combine all agent findings into an overall risk assessment.

        Returns:
            dict with overall_risk level, numeric score, evidence list, and recommendations.
        """
        risk_score = 0.0
        evidence = []
        recommendations = []

        # --- Lab contribution ---
        critical_count = lab_findings.get("critical_count", 0)
        abnormal_count = lab_findings.get("abnormal_count", 0)
        ml_risk = lab_findings.get("ml_risk_score", 0.0)

        if critical_count > 0:
            contribution = min(1.0, critical_count * 0.5) * self.RISK_WEIGHTS["critical_lab"]
            risk_score += contribution
            evidence.append(f"{critical_count} critical lab value(s) detected.")
            recommendations.append("Immediate clinical review of critical lab values.")

        if abnormal_count > 0:
            contribution = min(1.0, abnormal_count * 0.15) * self.RISK_WEIGHTS["abnormal_lab"]
            risk_score += contribution
            evidence.append(f"{abnormal_count} abnormal lab value(s) outside reference range.")
            if abnormal_count > 3:
                recommendations.append("Comprehensive metabolic panel re-evaluation suggested.")

        if ml_risk > 0.5:
            contribution = ml_risk * self.RISK_WEIGHTS["ml_risk"]
            risk_score += contribution
            evidence.append(f"ML risk model indicates elevated risk (score: {ml_risk:.2f}).")

        # --- ECG contribution ---
        ecg_class = ecg_findings.get("predicted_class", "NORM")
        ecg_confidence = ecg_findings.get("confidence", 0.0)

        if ecg_class == "ABNORMAL":
            contribution = ecg_confidence * self.RISK_WEIGHTS["abnormal_ecg"]
            risk_score += contribution
            evidence.append(f"ECG abnormality detected (confidence: {ecg_confidence:.1%}).")
            recommendations.append("Cardiology consultation recommended.")
            for abn in ecg_findings.get("abnormalities", []):
                evidence.append(f"ECG: {abn}")

        # --- Trend contribution ---
        sig_changes = trend_findings.get("significant_changes", [])
        worsening = [s for s in sig_changes if s.get("direction") == "rising" and s.get("measurement", "").lower() in
                     ("glucose", "hba1c", "cholesterol", "triglycerides", "creatinine", "alt", "ast", "bun",
                      "total bilirubin", "wbc", "tsh", "crp", "esr", "troponin i")]
        # Also count falling values that should be high
        improving_down = [s for s in sig_changes if s.get("direction") == "falling" and s.get("measurement", "").lower() in
                          ("hemoglobin", "rbc", "platelets", "albumin", "hdl", "hdl cholesterol", "egfr", "vitamin d", "vitamin b12")]

        total_worsening = len(worsening) + len(improving_down)
        if total_worsening > 0:
            contribution = min(1.0, total_worsening * 0.25) * self.RISK_WEIGHTS["significant_trend_worsening"]
            risk_score += contribution
            for w in worsening:
                evidence.append(f"Worsening trend: {w['description']}")
            for w in improving_down:
                evidence.append(f"Declining trend: {w['description']}")
            recommendations.append("Close monitoring of worsening trends; repeat labs in 2-4 weeks.")

        # --- Determine overall risk level ---
        risk_score = min(1.0, risk_score)

        if risk_score >= 0.6:
            overall_risk = "critical"
            recommendations.insert(0, "URGENT: Multiple high-risk indicators. Immediate physician review required.")
        elif risk_score >= 0.35:
            overall_risk = "high"
            recommendations.insert(0, "Elevated risk detected. Schedule appointment within 48 hours.")
        elif risk_score >= 0.15:
            overall_risk = "moderate"
            recommendations.insert(0, "Some concerning findings. Follow-up within 1-2 weeks recommended.")
        else:
            overall_risk = "low"
            if not recommendations:
                recommendations.append("Results appear normal. Continue routine monitoring.")

        return {
            "overall_risk": overall_risk,
            "risk_score": round(risk_score, 4),
            "evidence": evidence,
            "recommendations": recommendations,
            "needs_review": overall_risk in ("high", "critical") or critical_count > 0,
        }


# Singleton
risk_agent = RiskAgent()
