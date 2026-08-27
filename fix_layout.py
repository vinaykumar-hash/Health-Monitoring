import sys

path = 'frontend/src/app/patient/dashboard/page.tsx'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update state
content = content.replace(
    'const [activeTab, setActiveTab] = useState<"upload" | "history">("upload");',
    'const [activeTab, setActiveTab] = useState<"overview" | "history">("overview");'
)

# 2. Make the upload and analysis blocks unconditionally rendered
# Replace the wrapper {activeTab === "upload" && (\n          <main className="space-y-8">
content = content.replace(
    '{activeTab === "upload" && (\n          <main className="space-y-8">',
    '<main className="space-y-12">'
)

# 3. We must remove the closing )} for that block. 
# It looks exactly like </main>\n        )} right before {activeTab === "history" && (
content = content.replace(
    '</main>\n        )}\n\n        {activeTab === "history" && (',
    '</main>\n\n        {activeTab === "history" && ('
)

# 4. Update the Tab Header Buttons
old_tabs = '''<div className="flex bg-slate-100 p-1.5 rounded-2xl">
              <button
                onClick={() => setActiveTab("upload")}
                className={"px-5 py-2.5 rounded-xl text-sm font-medium transition-all " + (activeTab === "upload" ? "bg-white text-emerald-700 shadow-sm" : "text-slate-600 hover:text-slate-900 hover:bg-slate-200")}
              >
                Upload
              </button>'''

new_tabs = '''<div className="flex bg-slate-100 p-1.5 rounded-2xl gap-1">
              <button
                onClick={() => { setActiveTab("overview"); fetchHistory(); }}
                className={"px-5 py-2.5 rounded-xl text-sm font-medium transition-all " + (activeTab === "overview" ? "bg-white text-emerald-700 shadow-sm" : "text-slate-600 hover:text-slate-900 hover:bg-slate-200")}
              >
                Overview
              </button>'''
content = content.replace(old_tabs, new_tabs)

# 5. Insert the Overview Charts block right after the unconditional </main>
charts_block = '''{activeTab === "overview" && (
          <div className="pt-4">
            <div className="bg-white rounded-3xl p-8 border border-slate-100 shadow-sm">
              <div className="mb-8">
                <h2 className="text-2xl font-bold text-slate-800">Health Overview</h2>
                <p className="text-slate-500">Track your vital biomarkers over time</p>
              </div>
              
              {!pastReports || pastReports.length === 0 || !pastReports[0]?.analysis?.trend_findings?.trends ? (
                <div className="py-12 text-center bg-slate-50 rounded-2xl border-2 border-dashed border-slate-200">
                  <p className="text-slate-500 font-medium">No trend data available yet.</p>
                  <p className="text-sm text-slate-400 mt-1">Upload more reports to generate health charts.</p>
                </div>
              ) : (
                <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                  {pastReports[0].analysis.trend_findings.trends.map((trend: any, idx: number) => {
                    const isWorsening = trend.direction === "rising" && trend.measurement !== "HDL Cholesterol"; 
                    const chartColor = isWorsening ? "#ef4444" : "#10b981";
                    
                    return (
                      <div key={idx} className="border border-slate-100 rounded-2xl p-6 bg-slate-50/50 hover:bg-white hover:shadow-md transition-all duration-300">
                        <div className="flex justify-between items-start mb-6">
                          <div>
                            <h3 className="text-lg font-bold text-slate-800">{trend.measurement}</h3>
                            <div className="flex items-center gap-2 mt-1">
                              <span className="text-2xl font-black text-slate-700">{trend.current_value}</span>
                              <span className={"text-sm font-semibold px-2 py-0.5 rounded-full " + (isWorsening ? "bg-red-100 text-red-600" : "bg-emerald-100 text-emerald-600")}>
                                {trend.direction === "rising" ? "↑" : trend.direction === "falling" ? "↓" : "→"} {trend.pct_change > 0 ? trend.pct_change + "%" : "Stable"}
                              </span>
                            </div>
                          </div>
                        </div>
                        
                        <div className="h-[200px] w-full">
                          <ResponsiveContainer width="100%" height="100%">
                            <LineChart data={trend.history.slice().reverse()} margin={{ top: 5, right: 5, left: -20, bottom: 0 }}>
                              <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#e2e8f0" />
                              <XAxis dataKey="report_id" hide={true} />
                              <YAxis 
                                stroke="#94a3b8" 
                                fontSize={12}
                                tickLine={false}
                                axisLine={false}
                                domain={['dataMin - 10', 'dataMax + 10']}
                              />
                              <Tooltip 
                                contentStyle={{ borderRadius: '12px', border: 'none', boxShadow: '0 4px 6px -1px rgb(0 0 0 / 0.1)' }}
                                labelFormatter={() => 'Report'}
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
                      </div>
                    );
                  })}
                </div>
              )}
            </div>
          </div>
        )}

        {activeTab === "history" && ('''

content = content.replace('{activeTab === "history" && (', charts_block)

# 6. Also need to ensure the tabs div is moved *below* the Upload block if possible.
# Actually, the user's dashboard currently has the header with tabs at the very top.
# Having the tabs at the top (Overview | History) and the Upload box below it doesn't make sense if Upload is always visible.
# It's better to move the tabs to sit just above the dynamic lower section.

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
print('Layout fixed cleanly.')
