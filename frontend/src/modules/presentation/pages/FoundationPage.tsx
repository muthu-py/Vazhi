interface FoundationPageProps {
  backendStatus: string;
  isChecking: boolean;
  onCheck: () => void;
}

export function FoundationPage({
  backendStatus,
  isChecking,
  onCheck,
}: FoundationPageProps) {
  return (
    <main
      className="mx-auto max-w-2xl px-6 py-16 sm:py-24"
      aria-labelledby="project-name"
    >
      <header className="border-b border-slate-300 pb-8">
        <h1
          id="project-name"
          className="text-5xl font-semibold tracking-tight text-teal-900"
        >
          Vazhi
        </h1>
        <p className="mt-4 text-xl">
          A voice-first digital navigation assistant for older adults.
        </p>
      </header>
      <section aria-labelledby="stage" className="pt-8">
        <h2 id="stage" className="text-2xl font-semibold">
          Iteration 0 · Project Foundation
        </h2>
        <dl className="my-6 divide-y divide-slate-200 rounded-xl border border-slate-300 bg-white">
          <div className="flex flex-wrap justify-between gap-2 px-5 py-4">
            <dt>Frontend</dt>
            <dd className="font-medium">Ready</dd>
          </div>
          <div className="flex flex-wrap justify-between gap-2 px-5 py-4">
            <dt>Backend</dt>
            <dd className="font-medium">
              <span role="status">{backendStatus}</span>
            </dd>
          </div>
        </dl>
        <button
          type="button"
          onClick={onCheck}
          disabled={isChecking}
          className="min-h-14 rounded-lg border border-teal-800 px-5 font-medium text-teal-900 hover:bg-teal-50 focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-teal-900 disabled:border-slate-400 disabled:text-slate-600"
        >
          Check connection
        </button>
        <p className="mt-6 text-slate-700">
          Assistant features are planned for later iterations.
        </p>
      </section>
    </main>
  );
}
