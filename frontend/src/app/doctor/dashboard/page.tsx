"use client";
import { useState, useEffect } from "react";

const API = process.env.NEXT_PUBLIC_API_URL || "";

const riskBadge: Record<string, string> = {
  low: "bg-green-100 text-green-800",
  moderate: "bg-yellow-100 text-yellow-800",
  high: "bg-orange-100 text-orange-800",
  critical: "bg-red-100 text-red-800",
};

export default function DoctorDashboard() {
  const [pending, setPending] = useState<any[]>([]);
  const [history, setHistory] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);
  const [actionLoading, setActionLoading] = useState<string | null>(null);

  const fetchData = async () => {
    setLoading(true);
    try {
      const [pRes, hRes] = await Promise.all([
        fetch(API + "/reviews/pending"),
        fetch(API + "/reviews/history"),
      ]);
      setPending(await pRes.json());
      setHistory(await hRes.json());
    } catch (e) {
      console.error(e);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => { fetchData(); }, []);

  const handleAction = async (id: string, action: "approve" | "reject") => {
    setActionLoading(id);
    const notes = prompt("Enter doctor notes for " + action + ":") || "";
    try {
      await fetch(API + "/reviews/" + id + "/" + action, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ doctor_notes: notes }),
      });
      await fetchData();
    } catch (e) {
      console.error(e);
    } finally {
      setActionLoading(null);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 to-indigo-50">
      <header className="bg-white border-b border-slate-200 px-8 py-4 flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-slate-900">HealthAgent</h1>
          <p className="text-sm text-slate-500">Doctor Review Dashboard</p>
        </div>
        <div className="flex gap-4 items-center">
          <span className="text-sm bg-amber-100 text-amber-800 px-3 py-1 rounded-full font-medium">
            {pending.length} Pending
          </span>
          <a href="/patient/dashboard" className="text-sm text-blue-600 hover:underline">Patient View</a>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-6 py-8 space-y-8">
        {loading ? (
          <div className="text-center py-20 text-slate-500">Loading reviews...</div>
        ) : (
          <>
            <section>
              <h2 className="text-xl font-bold text-slate-800 mb-4">Pending Reviews ({pending.length})</h2>
              {pending.length === 0 ? (
                <div className="bg-white rounded-2xl border border-slate-100 p-12 text-center text-slate-500">
                  No pending reviews. All caught up!
                </div>
              ) : (
                <div className="space-y-4">
                  {pending.map((r) => (
                    <div key={r.id} className="bg-white rounded-2xl border border-slate-100 shadow-sm p-6">
                      <div className="flex items-start justify-between mb-4">
                        <div>
                          <span className={"inline-block px-3 py-1 rounded-full text-xs font-bold uppercase " + (riskBadge[r.risk_assessment?.overall_risk] || "")}>
                            {r.risk_assessment?.overall_risk} risk
                          </span>
                          <p className="text-xs text-slate-500 mt-1">Score: {((r.risk_assessment?.risk_score || 0) * 100).toFixed(1)}% | {r.created_at}</p>
                        </div>
                        <div className="flex gap-2">
                          <button
                            onClick={() => handleAction(r.id, "approve")}
                            disabled={actionLoading === r.id}
                            className="px-4 py-2 bg-green-600 text-white text-sm rounded-lg hover:bg-green-700 disabled:opacity-50 transition-colors"
                          >
                            Approve
                          </button>
                          <button
                            onClick={() => handleAction(r.id, "reject")}
                            disabled={actionLoading === r.id}
                            className="px-4 py-2 bg-red-600 text-white text-sm rounded-lg hover:bg-red-700 disabled:opacity-50 transition-colors"
                          >
                            Reject
                          </button>
                        </div>
                      </div>

                      <div className="mb-3">
                        <h4 className="text-sm font-semibold text-slate-700 mb-1">Evidence:</h4>
                        <ul className="text-sm text-slate-600 space-y-1">
                          {r.risk_assessment?.evidence?.map((e: string, i: number) => (
                            <li key={i} className="flex items-start gap-2"><span className="text-slate-400">-</span> {e}</li>
                          ))}
                        </ul>
                      </div>

                      <div className="mb-3">
                        <h4 className="text-sm font-semibold text-slate-700 mb-1">AI Recommendations:</h4>
                        <ul className="text-sm text-slate-600 space-y-1">
                          {r.recommended_actions?.map((a: string, i: number) => (
                            <li key={i} className="flex items-start gap-2"><span className="text-blue-400">*</span> {a}</li>
                          ))}
                        </ul>
                      </div>

                      <div className="grid grid-cols-4 gap-3 text-center text-sm mt-4">
                        <div className="bg-slate-50 rounded-lg p-2">
                          <div className="font-bold">{r.lab_findings?.total_measurements || 0}</div>
                          <div className="text-xs text-slate-500">Tests</div>
                        </div>
                        <div className="bg-green-50 rounded-lg p-2">
                          <div className="font-bold text-green-700">
                            {(r.lab_findings?.total_measurements || 0) - (r.lab_findings?.abnormal_count || 0) - (r.lab_findings?.critical_count || 0)}
                          </div>
                          <div className="text-xs text-green-600">Normal</div>
                        </div>
                        <div className="bg-yellow-50 rounded-lg p-2">
                          <div className="font-bold text-yellow-700">{r.lab_findings?.abnormal_count || 0}</div>
                          <div className="text-xs text-yellow-600">Abnormal</div>
                        </div>
                        <div className="bg-red-50 rounded-lg p-2">
                          <div className="font-bold text-red-700">{r.lab_findings?.critical_count || 0}</div>
                          <div className="text-xs text-red-600">Critical</div>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </section>

            <section>
              <h2 className="text-xl font-bold text-slate-800 mb-4">Review History ({history.length})</h2>
              {history.length === 0 ? (
                <div className="bg-white rounded-2xl border border-slate-100 p-8 text-center text-slate-500">No review history yet.</div>
              ) : (
                <div className="space-y-3">
                  {history.map((r) => (
                    <div key={r.id} className="bg-white rounded-xl border border-slate-100 p-4 flex items-center justify-between">
                      <div className="flex items-center gap-4">
                        <span className={"px-3 py-1 rounded-full text-xs font-bold uppercase " + (r.status === "approved" ? "bg-green-100 text-green-800" : "bg-red-100 text-red-800")}>
                          {r.status}
                        </span>
                        <span className={"px-2 py-0.5 rounded text-xs " + (riskBadge[r.risk_assessment?.overall_risk] || "")}>
                          {r.risk_assessment?.overall_risk} risk
                        </span>
                      </div>
                      <div className="text-sm text-slate-500">
                        {r.doctor_notes && <span className="italic mr-3">{r.doctor_notes}</span>}
                        {r.created_at}
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </section>
          </>
        )}
      </main>
    </div>
  );
}
