export interface TrendPoint {
  report_id: string;
  value: number;
  date: string;
  label: string;
}

export interface BiomarkerTrend {
  measurement: string;
  unit: string;
  current_value: number;
  previous_value: number | null;
  pct_change: number;
  direction: "rising" | "falling" | "stable" | "new";
  history: TrendPoint[];
}

/**
 * Aggregate biomarker histories chronologically across all patient reports
 * (expects `reports` ordered newest-first from `/patients/{id}/history`).
 */
export function buildBiomarkerTrends(reports: any[]): BiomarkerTrend[] {
  if (!reports || reports.length === 0) return [];

  const chronological = [...reports].reverse();
  const byName = new Map<string, { unit: string; history: TrendPoint[] }>();

  chronological.forEach((report, idx) => {
    const measurements = report.measurements || [];
    for (const m of measurements) {
      if (typeof m.value !== "number" || Number.isNaN(m.value)) continue;
      const entry: { unit: string; history: TrendPoint[] } = byName.get(m.name) ?? {
        unit: m.unit || "",
        history: [],
      };
      if (m.unit) entry.unit = m.unit;
      entry.history.push({
        report_id: report.id,
        value: m.value,
        date: report.report_date || "",
        label: `${report.report_date || "Report"} (#${idx + 1})`,
      });
      byName.set(m.name, entry);
    }
  });

  const trends: BiomarkerTrend[] = [];
  for (const [measurement, { unit, history }] of byName.entries()) {
    if (history.length === 0) continue;
    const recentHistory = history.slice(-10);
    const current_value = recentHistory[recentHistory.length - 1].value;
    const previous_value =
      recentHistory.length >= 2 ? recentHistory[recentHistory.length - 2].value : null;

    let pct_change = 0;
    let direction: BiomarkerTrend["direction"] = "new";

    if (previous_value !== null) {
      if (previous_value !== 0) {
        pct_change = ((current_value - previous_value) / Math.abs(previous_value)) * 100;
      }
      if (pct_change > 1) direction = "rising";
      else if (pct_change < -1) direction = "falling";
      else direction = "stable";
    }

    trends.push({
      measurement,
      unit,
      current_value,
      previous_value,
      pct_change: Number(pct_change.toFixed(1)),
      direction,
      history: recentHistory,
    });
  }

  return trends;
}
