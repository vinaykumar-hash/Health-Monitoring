"use client";
import { useState, useCallback, useEffect } from "react";
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from "recharts";
import { API } from "@/lib/api";
import { buildBiomarkerTrends } from "@/lib/trends";

const PATIENT_ID = "00000000-0000-0000-0000-000000000000";

type RiskLevel = "low" | "moderate" | "high" | "critical";

const riskColors: Record<RiskLevel, string> = {
  low: "bg-green-100 text-green-800 border-green-300",
  moderate: "bg-yellow-100 text-yellow-800 border-yellow-300",
  high: "bg-orange-100 text-orange-800 border-orange-300",
  critical: "bg-red-100 text-red-800 border-red-300",
};

const riskBadgeColors: Record<RiskLevel, string> = {
  low: "bg-green-500",
  moderate: "bg-yellow-500",
  high: "bg-orange-500",
  critical: "bg-red-500",
};

const flagColors: Record<string, string> = {
  normal: "text-green-600",
  low: "text-emerald-600",
  high: "text-orange-600",
  critical: "text-red-600 font-bold",
  unknown: "text-gray-500",
};

export default function PatientDashboard() {
  const [isUploading, setIsUploading] = useState(false);
  const [analysisResult, setAnalysisResult] = useState<any>(null);
  const [dragOver, setDragOver] = useState(false);
  const [error, setError] = useState("");
  const [selectedMeasurement, setSelectedMeasurement] = useState<any>(null);
  const [pastReports, setPastReports] = useState<any[]>([]);
  const [expandedReport, setExpandedReport] = useState<string | null>(null);
  const [uploadType, setUploadType] = useState<"blood_test" | "ecg">("blood_test");
  const [activeTab, setActiveTab] = useState<"upload" | "history">("upload");

  const fetchHistory = async () => {
    try {
      const res = await fetch(API + "/patients/" + PATIENT_ID + "/history");
      if (res.ok) {
        const data = await res.json();
        setPastReports(data);
      }
    } catch (e) {
      console.error("Failed to fetch history", e);
    }
  };

  useEffect(() => {
    fetchHistory();
  }, []);

  const uploadFile = async (file: File) => {
    setIsUploading(true);
    setError("");
    setAnalysisResult(null);

    const formData = new FormData();
    formData.append("file", file);
    formData.append("patient_id", PATIENT_ID);
    formData.append("report_type", uploadType);
    formData.append("report_date", new Date().toISOString().split("T")[0]);

    try {
      const res = await fetch(API + "/reports/upload", { method: "POST", body: formData });
      if (!res.ok) {
        const errData = await res.json().catch(() => ({}));
        throw new Error(errData.detail || "Upload failed");
      }
      const data = await res.json();
      setAnalysisResult(data);
      fetchHistory();
    } catch (e: any) {
      setError(e.message || "Failed to connect to backend.");
    } finally {
      setIsUploading(false);
    }
  };

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files?.[0]) uploadFile(e.target.files[0]);
  };

  const handleDrop = useCallback((e: React.DragEvent) => {
    e.preventDefault();
    setDragOver(false);
    if (e.dataTransfer.files?.[0]) uploadFile(e.dataTransfer.files[0]);
  }, []);

  const risk = analysisResult?.risk_assessment;
  const riskLevel: RiskLevel = risk?.overall_risk || "low";
  const uploadBoxClass = "border-2 border-dashed rounded-2xl py-24 px-12 min-h-[350px] flex flex-col justify-center items-center text-center transition-all " + (dragOver ? "border-emerald-500 bg-emerald-50 scale-[1.02] shadow-lg" : "border-slate-300 bg-white hover:border-emerald-400 hover:bg-slate-50");
  const riskBannerClass = "p-6 rounded-2xl border-2 " + riskColors[riskLevel];
  const overviewTrends = buildBiomarkerTrends(pastReports);

  const toggleReport = (id: string) => {
    setExpandedReport(expandedReport === id ? null : id);
  };

  const renderAnalysisDetail = (report: any) => {
    const a = report.analysis;
    if (!a) return <p className="text-slate-500 text-sm italic">No analysis available for this report.</p>;
    const rLevel: RiskLevel = a.risk_assessment?.overall_risk || "low";
    return (
      <div className="space-y-4 mt-4">
        <div className={"p-4 rounded-xl border " + riskColors[rLevel]}>
          <div className="flex items-center justify-between">
            <div>
              <span className="text-sm font-bold uppercase">Overall Risk: {rLevel}</span>
              <span className="ml-3 text-xs">Score: {((a.risk_assessment?.risk_score || 0) * 100).toFixed(1)}%</span>
            </div>
            <span className={"inline-block w-3 h-3 rounded-full " + riskBadgeColors[rLevel]}></span>
          </div>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div className="bg-slate-50 rounded-xl p-4">
            <h5 className="font-semibold text-slate-700 text-sm mb-3">Measurements ({report.measurements_extracted})</h5>
            {report.measurements?.length > 0 ? (
                            <table className="w-full text-xs">
                <thead>
                  <tr className="border-b border-slate-200">
                    <th className="text-left py-1.5 text-slate-500">Test</th>
                    <th className="text-left py-1.5 text-slate-500">Value</th>
                    <th className="text-left py-1.5 text-slate-500">Ref</th>
                    <th className="text-left py-1.5 text-slate-500">Status</th>
                    <th className="text-left py-1.5 text-slate-500">Info</th>
                  </tr>
                </thead>
                <tbody>
                  {report.measurements.map((m: any, i: number) => (
                    <tr key={i} className="border-b border-slate-100 hover:bg-slate-50">
                      <td className="py-1.5 font-medium">{m.name}</td>
                      <td className="py-1.5">{m.value} {m.unit}</td>
                      <td className="py-1.5 text-slate-400">{m.reference_range}</td>
                      <td className={"py-1.5 uppercase font-bold " + (flagColors[m.flag] || "")}>{m.flag}</td>
                      <td className="py-1.5">
                        {m.medical_reference && (
                          <button
                            onClick={(e) => { e.stopPropagation(); setSelectedMeasurement(m); }}
                            className="text-emerald-500 hover:text-emerald-700 rounded transition-colors"
                            title="Learn More"
                          >
                            <svg className="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
                            </svg>
                          </button>
                        )}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            ) : (
              <p className="text-slate-400 text-xs">No measurements extracted.</p>
            )}
          </div>

          <div className="space-y-4">
            <div className="bg-slate-50 rounded-xl p-4">
              <h5 className="font-semibold text-slate-700 text-sm mb-2">Lab Analysis</h5>
              <p className="text-xs text-slate-600 mb-2">{a.lab_findings?.summary}</p>
              <div className="grid grid-cols-3 gap-2 text-center">
                <div className="bg-green-50 rounded-lg p-2">
                  <div className="text-lg font-bold text-green-700">{(a.lab_findings?.total_measurements || 0) - (a.lab_findings?.abnormal_count || 0) - (a.lab_findings?.critical_count || 0)}</div>
                  <div className="text-[10px] text-green-600">Normal</div>
                </div>
                <div className="bg-yellow-50 rounded-lg p-2">
                  <div className="text-lg font-bold text-yellow-700">{a.lab_findings?.abnormal_count || 0}</div>
                  <div className="text-[10px] text-yellow-600">Abnormal</div>
                </div>
                <div className="bg-red-50 rounded-lg p-2">
                  <div className="text-lg font-bold text-red-700">{a.lab_findings?.critical_count || 0}</div>
                  <div className="text-[10px] text-red-600">Critical</div>
                </div>
              </div>
            </div>

            <div className="bg-slate-50 rounded-xl p-4">
              <h5 className="font-semibold text-slate-700 text-sm mb-2">Trend Analysis</h5>
              <p className="text-xs text-slate-600">{a.trend_findings?.summary || "No trend data available."}</p>
              {a.trend_findings?.significant_changes?.length > 0 && (
                <ul className="mt-2 space-y-1">
                  {a.trend_findings.significant_changes.map((s: any, i: number) => (
                    <li key={i} className="text-xs text-slate-600 flex items-center gap-1">
                      <span className={s.direction === "rising" ? "text-red-500" : "text-emerald-500"}>{s.direction === "rising" ? "\u2191" : "\u2193"}</span>
                      <span>{s.description}</span>
                    </li>
                  ))}
                </ul>
              )}
            </div>
          </div>
        </div>

        <div className="bg-slate-50 rounded-xl p-4">
          <h5 className="font-semibold text-slate-700 text-sm mb-2">Recommendations</h5>
          <ul className="space-y-1">
            {a.recommended_actions?.map((r: string, i: number) => (
              <li key={i} className="text-xs text-slate-600 flex items-start gap-2">
                <span className="text-emerald-500 mt-0.5">{"\u2022"}</span>
                <span>{r}</span>
              </li>
            ))}
          </ul>
          {a.status === "approved" && (
            <div className="mt-3 p-2 bg-green-50 rounded-lg border border-green-200 text-xs text-green-700 flex items-center gap-2">
              <span>{"\u2713"}</span> Approved by doctor{a.doctor_notes ? ": " + a.doctor_notes : ""}
            </div>
          )}
          {a.status === "rejected" && (
            <div className="mt-3 p-2 bg-red-50 rounded-lg border border-red-200 text-xs text-red-700 flex items-center gap-2">
              <span>{"\u2717"}</span> Rejected by doctor{a.doctor_notes ? ": " + a.doctor_notes : ""}
            </div>
          )}
          {a.status === "pending_review" && (
            <div className="mt-3 p-2 bg-amber-50 rounded-lg border border-amber-200 text-xs text-amber-700">
              Awaiting doctor review
            </div>
          )}
        </div>

        {a.risk_assessment?.evidence?.length > 0 && (
          <div className="bg-slate-50 rounded-xl p-4">
            <h5 className="font-semibold text-slate-700 text-sm mb-2">Evidence and Reasoning</h5>
            <ul className="space-y-1">
              {a.risk_assessment.evidence.map((e: string, i: number) => (
                <li key={i} className="text-xs text-slate-600 flex items-start gap-2">
                  <span className="text-slate-400">{"-"}</span> {e}
                </li>
              ))}
            </ul>
          </div>
        )}
      </div>
    );
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 to-emerald-50">
      <header className="bg-white border-b border-slate-200 px-8 py-4 flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-slate-900">HealthAgent</h1>
          <p className="text-sm text-slate-500">Patient Dashboard</p>
        </div>
        <a href="/doctor/dashboard" className="text-sm text-emerald-600 hover:underline">Doctor Dashboard</a>
      </header>

            
      <div className="w-full max-w-[1800px] mx-auto px-6 py-6">
        {selectedMeasurement && (
          <div className="fixed inset-0 bg-slate-900/50 flex items-center justify-center p-4 z-50 overflow-y-auto backdrop-blur-sm">
            <div className="bg-white rounded-2xl shadow-xl max-w-2xl w-full p-6 m-auto">
              <div className="flex justify-between items-start mb-4 border-b border-slate-100 pb-4">
                <div>
                  <h2 className="text-2xl font-bold text-slate-800">{selectedMeasurement.name}</h2>
                  <div className="flex items-center gap-3 mt-1 text-sm">
                    <span className="text-slate-500">Your Value: <strong className="text-slate-800">{selectedMeasurement.value} {selectedMeasurement.unit}</strong></span>
                    <span className="text-slate-300">|</span>
                    <span className="text-slate-500">Reference: <strong className="text-slate-800">{selectedMeasurement.reference_range}</strong></span>
                    <span className="text-slate-300">|</span>
                    <span className={"uppercase font-bold " + (flagColors[selectedMeasurement.flag] || "")}>{selectedMeasurement.flag}</span>
                  </div>
                </div>
                <button onClick={() => setSelectedMeasurement(null)} className="text-slate-400 hover:text-slate-600 bg-slate-100 hover:bg-slate-200 rounded-full p-2 transition-colors">
                  <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
                  </svg>
                </button>
              </div>

              {selectedMeasurement.medical_reference && (
                <div className="space-y-5 text-sm text-slate-600">
                  <div className="bg-emerald-50/50 p-4 rounded-xl border border-emerald-100/50">
                    <h3 className="font-semibold text-slate-800 mb-1">What it measures</h3>
                    <p>{selectedMeasurement.medical_reference.what_it_measures}</p>
                  </div>
                  
                  <div>
                    <h3 className="font-semibold text-slate-800 mb-1">Why it matters</h3>
                    <p>{selectedMeasurement.medical_reference.why_it_matters}</p>
                  </div>

                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                    <div className="bg-orange-50/50 p-4 rounded-xl border border-orange-100/50">
                      <h3 className="font-semibold text-orange-900 mb-1 flex items-center gap-2">
                        <svg className="w-4 h-4 text-orange-500" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 10l7-7m0 0l7 7m-7-7v18" /></svg>
                        When it's high
                      </h3>
                      <p className="text-orange-800">{selectedMeasurement.medical_reference.when_high}</p>
                    </div>
                    <div className="bg-emerald-50/50 p-4 rounded-xl border border-emerald-100/50">
                      <h3 className="font-semibold text-emerald-900 mb-1 flex items-center gap-2">
                        <svg className="w-4 h-4 text-emerald-500" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 14l-7 7m0 0l-7-7m7 7V3" /></svg>
                        When it's low
                      </h3>
                      <p className="text-emerald-800">{selectedMeasurement.medical_reference.when_low}</p>
                    </div>
                  </div>

                  <div className="pt-4 border-t border-slate-100">
                    <h3 className="font-semibold text-slate-800 mb-3">Trusted Official References</h3>
                    <div className="flex flex-wrap gap-2">
                      {selectedMeasurement.medical_reference.sources?.map((source: any, i: number) => (
                        <a 
                          key={i} 
                          href={source.url} 
                          target="_blank" 
                          rel="noopener noreferrer"
                          className="inline-flex items-center gap-1.5 px-3 py-1.5 bg-slate-100 hover:bg-slate-200 text-slate-700 rounded-lg text-xs font-medium transition-colors"
                        >
                          <svg className="w-3.5 h-3.5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14" />
                          </svg>
                          {source.name}
                        </a>
                      ))}
                    </div>
                  </div>
                </div>
              )}
            </div>
          </div>
        )}

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          <div className="space-y-8">
            <div className="flex justify-between items-center bg-white p-4 rounded-xl shadow-sm border border-emerald-100/50">
              <h2 className="text-lg font-bold text-slate-800">Select Report Type</h2>
              <div className="flex bg-slate-100 rounded-lg p-1">
                <button
                  onClick={() => setUploadType("blood_test")}
                  className={`px-4 py-1.5 text-sm font-medium rounded-md transition-colors ${uploadType === "blood_test" ? "bg-white text-emerald-700 shadow-sm" : "text-slate-500 hover:text-slate-700"}`}
                >
                  Blood Test
                </button>
                <button
                  onClick={() => setUploadType("ecg")}
                  className={`px-4 py-1.5 text-sm font-medium rounded-md transition-colors ${uploadType === "ecg" ? "bg-white text-emerald-700 shadow-sm" : "text-slate-500 hover:text-slate-700"}`}
                >
                  ECG Scan
                </button>
              </div>
            </div>

            <div
              onDragOver={(e) => { e.preventDefault(); setDragOver(true); }}
              onDragLeave={() => setDragOver(false)}
              onDrop={handleDrop}
              className={uploadBoxClass}
            >
              <div className="w-20 h-20 bg-emerald-50 rounded-full flex items-center justify-center mb-6 text-emerald-500">
                <svg className="w-10 h-10" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12" />
                </svg>
              </div>
              <h2 className="text-2xl font-bold text-slate-800 mb-3">Upload Medical Report</h2>
              <p className="text-slate-500 mb-8 text-lg">Drag and drop a PDF or image, or click to browse</p>
              <label className="inline-flex items-center px-8 py-4 bg-emerald-600 text-white rounded-xl hover:bg-emerald-700 hover:shadow-md cursor-pointer transition-all font-bold text-lg">
                {isUploading ? "Analyzing..." : "Choose File"}
                <input type="file" className="hidden" onChange={handleFileChange} disabled={isUploading} accept=".pdf,.png,.jpg,.jpeg" />
              </label>
            </div>

            {error && <div className="bg-red-50 border border-red-200 text-red-700 p-4 rounded-xl">{error}</div>}

            {analysisResult && (
              <div className="space-y-6">
                <div className={riskBannerClass}>
                  <div className="flex items-center justify-between">
                    <div>
                      <h3 className="text-lg font-bold uppercase">Overall Risk: {riskLevel}</h3>
                      <p className="text-sm mt-1">Risk Score: {(risk?.risk_score * 100).toFixed(1)}%</p>
                    </div>
                    <div className="text-4xl">
                      {riskLevel === "low" ? "OK" : riskLevel === "moderate" ? "!!" : riskLevel === "high" ? "!!!" : "ALERT"}
                    </div>
                  </div>
                </div>


                  {/* ECG Vision Analysis Card */}
                  {analysisResult.ecg_findings && analysisResult.ecg_findings.predicted_class !== "N/A" && (
                    <div className="bg-white p-6 rounded-2xl shadow-sm border border-emerald-100/50 relative overflow-hidden group">
                      <div className="absolute top-0 right-0 w-32 h-32 bg-emerald-50 rounded-bl-full -z-10 group-hover:scale-110 transition-transform"></div>
                      
                      <div className="flex justify-between items-center mb-6">
                        <h2 className="text-lg font-bold text-slate-800 flex items-center gap-2">
                          <svg className="w-5 h-5 text-emerald-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 6a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2H6a2 2 0 01-2-2V6zM14 6a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2h-2a2 2 0 01-2-2V6zM4 16a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2H6a2 2 0 01-2-2v-2zM14 16a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2h-2a2 2 0 01-2-2v-2z" />
                          </svg>
                          ECG Vision Analysis
                        </h2>
                        <div className={`px-4 py-1.5 rounded-full text-xs font-bold ${analysisResult.ecg_findings.predicted_class === "NORM" ? "bg-emerald-100 text-emerald-800" : "bg-red-100 text-red-800"}`}>
                          {analysisResult.ecg_findings.predicted_class === "NORM" ? "NORMAL RHYTHM" : "ABNORMALITY DETECTED"}
                        </div>
                      </div>
                      
                      <div className="mb-4">
                        <p className="text-sm text-slate-600 font-medium">Model Confidence: <span className="text-slate-800">{Math.round(analysisResult.ecg_findings.confidence * 100)}%</span></p>
                        <div className="w-full bg-slate-100 h-2 rounded-full mt-2 overflow-hidden">
                          <div className={`h-full rounded-full ${analysisResult.ecg_findings.predicted_class === "NORM" ? "bg-emerald-500" : "bg-red-500"}`} style={{width: `${analysisResult.ecg_findings.confidence * 100}%`}}></div>
                        </div>
                      </div>
                      
                      {analysisResult.ecg_findings.abnormalities && analysisResult.ecg_findings.abnormalities.length > 0 && (
                        <div className="mt-4 bg-red-50/50 p-4 rounded-xl border border-red-100/50">
                          <h3 className="text-sm font-semibold text-red-800 mb-2">Visual Findings:</h3>
                          <ul className="space-y-1.5">
                            {analysisResult.ecg_findings.abnormalities.map((item: any, idx: number) => (
                              <li key={idx} className="text-sm text-red-700 flex items-start gap-2">
                                <span className="text-red-400 mt-0.5">&bull;</span>
                                {item}
                              </li>
                            ))}
                          </ul>
                        </div>
                      )}
                    </div>
                  )}
                <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                  <div className="bg-white rounded-2xl shadow-sm border border-slate-100 p-6">
                    <h3 className="text-lg font-semibold text-slate-800 mb-4">Extracted Measurements ({analysisResult.measurements_extracted})</h3>
                    {analysisResult.measurements?.length > 0 ? (
                      <div className="overflow-x-auto">
                                            <table className="w-full text-sm">
                      <thead>
                        <tr className="border-b border-slate-200">
                          <th className="text-left py-2 text-slate-600">Test</th>
                          <th className="text-left py-2 text-slate-600">Value</th>
                          <th className="text-left py-2 text-slate-600">Reference</th>
                          <th className="text-left py-2 text-slate-600">Status</th>
                          <th className="text-left py-2 text-slate-600">Info</th>
                        </tr>
                      </thead>
                      <tbody>
                        {analysisResult.measurements.map((m: any, i: number) => (
                          <tr key={i} className="border-b border-slate-50 hover:bg-slate-50">
                            <td className="py-2 font-medium">{m.name}</td>
                            <td className="py-2">{m.value} {m.unit}</td>
                            <td className="py-2 text-slate-500">{m.reference_range}</td>
                            <td className={"py-2 uppercase text-xs font-bold " + (flagColors[m.flag] || "")}>{m.flag}</td>
                            <td className="py-2">
                              {m.medical_reference && (
                                <button
                                  onClick={() => setSelectedMeasurement(m)}
                                  className="text-emerald-500 hover:text-emerald-700 p-1 rounded hover:bg-emerald-50 transition-colors"
                                  title="Learn More"
                                >
                                  <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
                                  </svg>
                                </button>
                              )}
                            </td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                      </div>
                    ) : (
                      <p className="text-slate-500">No measurements could be extracted. Try uploading a clearer report.</p>
                    )}
                  </div>

                  <div className="bg-white rounded-2xl shadow-sm border border-slate-100 p-6">
                    <h3 className="text-lg font-semibold text-slate-800 mb-4">Lab Analysis</h3>
                    <p className="text-sm text-slate-600 mb-3">{analysisResult.lab_findings?.summary}</p>
                    <div className="grid grid-cols-3 gap-3 text-center">
                      <div className="bg-green-50 rounded-lg p-3">
                        <div className="text-2xl font-bold text-green-700">
                          {(analysisResult.lab_findings?.total_measurements || 0) - (analysisResult.lab_findings?.abnormal_count || 0) - (analysisResult.lab_findings?.critical_count || 0)}
                        </div>
                        <div className="text-xs text-green-600">Normal</div>
                      </div>
                      <div className="bg-yellow-50 rounded-lg p-3">
                        <div className="text-2xl font-bold text-yellow-700">{analysisResult.lab_findings?.abnormal_count || 0}</div>
                        <div className="text-xs text-yellow-600">Abnormal</div>
                      </div>
                      <div className="bg-red-50 rounded-lg p-3">
                        <div className="text-2xl font-bold text-red-700">{analysisResult.lab_findings?.critical_count || 0}</div>
                        <div className="text-xs text-red-600">Critical</div>
                      </div>
                    </div>
                  </div>

                  <div className="bg-white rounded-2xl shadow-sm border border-slate-100 p-6">
                    <h3 className="text-lg font-semibold text-slate-800 mb-4">Trend Analysis</h3>
                    <p className="text-sm text-slate-600 mb-3">{analysisResult.trend_findings?.summary}</p>
                    {analysisResult.trend_findings?.significant_changes?.length > 0 && (
                      <ul className="space-y-2">
                        {analysisResult.trend_findings.significant_changes.map((s: any, i: number) => (
                          <li key={i} className="flex items-center gap-2 text-sm">
                            <span>{s.direction === "rising" ? "UP" : "DOWN"}</span>
                            <span>{s.description}</span>
                          </li>
                        ))}
                      </ul>
                    )}
                  </div>

                  <div className="bg-white rounded-2xl shadow-sm border border-slate-100 p-6">
                    <h3 className="text-lg font-semibold text-slate-800 mb-4">Recommendations</h3>
                    <ul className="space-y-3">
                      {analysisResult.recommended_actions?.map((r: string, i: number) => (
                        <li key={i} className="flex items-start gap-3 text-sm text-slate-700">
                          <span className="text-emerald-500 mt-0.5">*</span>
                          <span>{r}</span>
                        </li>
                      ))}
                    </ul>
                    {analysisResult.review_status === "pending_review" && (
                      <div className="mt-4 p-3 bg-amber-50 rounded-lg border border-amber-200 text-sm text-amber-700">
                        This report has been flagged for doctor review.
                      </div>
                    )}
                  </div>
                </div>

                {risk?.evidence?.length > 0 && (
                  <div className="bg-white rounded-2xl shadow-sm border border-slate-100 p-6">
                    <h3 className="text-lg font-semibold text-slate-800 mb-4">Evidence and Reasoning</h3>
                    <ul className="space-y-2">
                      {risk.evidence.map((e: string, i: number) => (
                        <li key={i} className="text-sm text-slate-600 flex items-start gap-2">
                          <span className="text-slate-400">-</span> {e}
                        </li>
                      ))}
                    </ul>
                  </div>
                )}
              </div>
            )}
          </div>
          
          <div className="space-y-8">
            
            <div className="bg-white rounded-3xl p-8 border border-slate-100 shadow-sm h-full">
              <div className="mb-8">
                <h2 className="text-2xl font-bold text-slate-800">Health Overview</h2>
                <p className="text-slate-500">Track your vital biomarkers over time</p>
              </div>
              
              {overviewTrends.length === 0 ? (
                <div className="py-12 text-center bg-slate-50 rounded-2xl border-2 border-dashed border-slate-200">
                  <p className="text-slate-500 font-medium">No trend data available yet.</p>
                  <p className="text-sm text-slate-400 mt-1">Upload more reports to generate health charts.</p>
                </div>
              ) : (
                <div className="grid grid-cols-1 xl:grid-cols-2 gap-6">
                  {overviewTrends.map((trend, idx) => {
                    const isWorsening = trend.direction === "rising" && trend.measurement !== "HDL Cholesterol"; 
                    const chartColor = isWorsening ? "#ef4444" : "#10b981";
                    const hasTrendLine = trend.history.length >= 2;
                    
                    return (
                      <div key={idx} className="border border-slate-100 rounded-2xl p-6 bg-slate-50/50 hover:bg-white hover:shadow-md transition-all duration-300">
                        <div className="flex justify-between items-start mb-6">
                          <div>
                            <h3 className="text-lg font-bold text-slate-800">{trend.measurement}</h3>
                            <div className="flex items-center gap-2 mt-1">
                              <span className="text-2xl font-black text-slate-700">
                                {trend.current_value}
                                {trend.unit ? <span className="text-sm font-medium text-slate-400 ml-1">{trend.unit}</span> : null}
                              </span>
                              <span className={"text-sm font-semibold px-2 py-0.5 rounded-full " + (isWorsening ? "bg-red-100 text-red-600" : "bg-emerald-100 text-emerald-600")}>
                                {!hasTrendLine
                                  ? "Baseline"
                                  : trend.direction === "stable"
                                    ? "→ Stable"
                                    : `${trend.direction === "rising" ? "↑" : "↓"} ${Math.abs(trend.pct_change)}%`}
                              </span>
                            </div>
                          </div>
                        </div>
                        
                        <div className="h-[200px] w-full">
                          <ResponsiveContainer width="100%" height="100%">
                            <LineChart data={trend.history} margin={{ top: 5, right: 5, left: -20, bottom: 0 }}>
                              <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#e2e8f0" />
                              <XAxis dataKey="label" hide={true} />
                              <YAxis 
                                stroke="#94a3b8" 
                                fontSize={12}
                                tickLine={false}
                                axisLine={false}
                                domain={['auto', 'auto']}
                              />
                              <Tooltip 
                                contentStyle={{ borderRadius: '12px', border: 'none', boxShadow: '0 4px 6px -1px rgb(0 0 0 / 0.1)' }}
                                labelFormatter={(label) => String(label)}
                              />
                              <Line 
                                type="monotone" 
                                dataKey="value" 
                                stroke={chartColor} 
                                strokeWidth={3}
                                dot={{ fill: chartColor, strokeWidth: 2, r: 4 }}
                                activeDot={{ r: 6, strokeWidth: 0 }}
                                animationDuration={1500}
                              />
                            </LineChart>
                          </ResponsiveContainer>
                        </div>
                        {!hasTrendLine && (
                          <p className="text-xs text-slate-400 mt-2 text-center">
                            Upload another report with {trend.measurement} to draw a trend line.
                          </p>
                        )}
                      </div>
                    );
                  })}
                </div>
              )}
            </div>

          </div>
        </div>
        
        <div className="mt-16 pt-8 border-t border-slate-200">
          <h2 className="text-2xl font-bold text-slate-800 mb-6">Past Reports</h2>
          <div className="space-y-4">
            {pastReports.length === 0 ? (
              <div className="bg-white rounded-2xl shadow-sm border border-slate-100 p-12 text-center">
                <p className="text-slate-500 text-lg">No past reports found.</p>
                <p className="text-slate-400 text-sm mt-2">Upload a medical report to get started.</p>
              </div>
            ) : (
              pastReports.map((report: any) => {
                const rLevel: RiskLevel = report.analysis?.risk_assessment?.overall_risk || "low";
                const isExpanded = expandedReport === report.id;
                return (
                  <div key={report.id} className="bg-white rounded-2xl shadow-sm border border-slate-100 overflow-hidden transition-all">
                    <button
                      onClick={() => toggleReport(report.id)}
                      className="w-full px-6 py-4 flex items-center justify-between hover:bg-slate-50 transition-colors text-left"
                    >
                      <div className="flex items-center gap-4">
                        <span className={"w-3 h-3 rounded-full " + riskBadgeColors[rLevel]}></span>
                        <div>
                          <h4 className="font-semibold text-slate-800">
                            {report.report_type.replace("_", " ").replace(/\b\w/g, (c: string) => c.toUpperCase())}
                          </h4>
                          <p className="text-xs text-slate-500">{report.report_date} &bull; {report.measurements_extracted} measurements</p>
                        </div>
                      </div>
                      <div className="flex items-center gap-3">
                        <span className={"text-xs px-2.5 py-1 rounded-full font-medium uppercase " + riskColors[rLevel]}>
                          {rLevel}
                        </span>
                        {report.analysis?.status === "approved" && (
                          <span className="text-xs px-2.5 py-1 rounded-full bg-green-100 text-green-700 font-medium">Approved</span>
                        )}
                        {report.analysis?.status === "pending_review" && (
                          <span className="text-xs px-2.5 py-1 rounded-full bg-amber-100 text-amber-700 font-medium">Pending</span>
                        )}
                        {report.analysis?.status === "rejected" && (
                          <span className="text-xs px-2.5 py-1 rounded-full bg-red-100 text-red-700 font-medium">Rejected</span>
                        )}
                        <span className={"text-slate-400 transition-transform " + (isExpanded ? "rotate-180" : "")}>
                          {"\u25BC"}
                        </span>
                      </div>
                    </button>

                    {isExpanded && (
                      <div className="px-6 pb-6 border-t border-slate-100">
                        {renderAnalysisDetail(report)}
                      </div>
                    )}
                  </div>
                );
              })
            )}
          </div>
        </div>
      </div>
    </div>
  );
}

