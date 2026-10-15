import sys
import re

path = "frontend/src/app/patient/dashboard/page.tsx"
with open(path, "r", encoding="utf-8") as f:
    content = f.read()

# Add the ECG findings section below the lab analysis card.
target_ui = '''        {/* Left Column */}
        <div className="space-y-6">'''

ecg_ui = '''        {/* Left Column */}
        <div className="space-y-6">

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
                <div className={px-4 py-1.5 rounded-full text-xs font-bold }>
                  {analysisResult.ecg_findings.predicted_class === "NORM" ? "NORMAL RHYTHM" : "ABNORMALITY DETECTED"}
                </div>
              </div>
              
              <div className="mb-4">
                <p className="text-sm text-slate-600 font-medium">Model Confidence: <span className="text-slate-800">{Math.round(analysisResult.ecg_findings.confidence * 100)}%</span></p>
                <div className="w-full bg-slate-100 h-2 rounded-full mt-2 overflow-hidden">
                  <div className={h-full rounded-full } style={{width: ${analysisResult.ecg_findings.confidence * 100}%}}></div>
                </div>
              </div>
              
              {analysisResult.ecg_findings.abnormalities && analysisResult.ecg_findings.abnormalities.length > 0 && (
                <div className="mt-4 bg-red-50/50 p-4 rounded-xl border border-red-100/50">
                  <h3 className="text-sm font-semibold text-red-800 mb-2">Visual Findings:</h3>
                  <ul className="space-y-1.5">
                    {analysisResult.ecg_findings.abnormalities.map((item: string, idx: number) => (
                      <li key={idx} className="text-sm text-red-700 flex items-start gap-2">
                        <span className="text-red-400 mt-0.5">•</span>
                        {item}
                      </li>
                    ))}
                  </ul>
                </div>
              )}
            </div>
          )}'''

if "ECG Vision Analysis" not in content:
    content = content.replace(target_ui, ecg_ui)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated page.tsx with ECG vision UI")
else:
    print("ECG Vision UI already exists")
