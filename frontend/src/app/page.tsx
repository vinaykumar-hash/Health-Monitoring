import Link from "next/link";

export default function Home() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-blue-900 to-indigo-900 flex items-center justify-center">
      <div className="text-center space-y-8">
        <div className="space-y-4">
          <h1 className="text-6xl font-bold text-white">HealthAgent</h1>
          <p className="text-xl text-blue-200 max-w-lg mx-auto">
            Agentic AI-Powered Healthcare Decision Support and Longitudinal Health Monitoring
          </p>
          <p className="text-sm text-blue-300">
            Upload medical reports - AI-powered analysis - Doctor review workflow
          </p>
        </div>

        <div className="flex gap-6 justify-center">
          <Link
            href="/patient/dashboard"
            className="px-8 py-4 bg-blue-600 text-white rounded-2xl font-semibold hover:bg-blue-500 transition-all shadow-lg hover:shadow-xl text-lg"
          >
            Patient Dashboard
          </Link>
          <Link
            href="/doctor/dashboard"
            className="px-8 py-4 bg-white text-slate-900 rounded-2xl font-semibold hover:bg-slate-100 transition-all shadow-lg hover:shadow-xl text-lg"
          >
            Doctor Dashboard
          </Link>
        </div>

        <div className="grid grid-cols-3 gap-6 max-w-2xl mx-auto mt-12 text-left">
          <div className="bg-white/10 backdrop-blur rounded-xl p-4 border border-white/20">
            <h3 className="font-semibold text-white text-sm">OCR Extraction</h3>
            <p className="text-blue-200 text-xs mt-1">Automated extraction of lab values from PDF reports</p>
          </div>
          <div className="bg-white/10 backdrop-blur rounded-xl p-4 border border-white/20">
            <h3 className="font-semibold text-white text-sm">Multi-Agent AI</h3>
            <p className="text-blue-200 text-xs mt-1">Lab, ECG, Trend and Risk agents analyze your data</p>
          </div>
          <div className="bg-white/10 backdrop-blur rounded-xl p-4 border border-white/20">
            <h3 className="font-semibold text-white text-sm">Doctor Review</h3>
            <p className="text-blue-200 text-xs mt-1">Human-in-the-loop approval of AI recommendations</p>
          </div>
        </div>

        <p className="text-xs text-blue-400 mt-8">
          Academic prototype - not for clinical use. Medical decisions require licensed healthcare professionals.
        </p>
      </div>
    </div>
  );
}