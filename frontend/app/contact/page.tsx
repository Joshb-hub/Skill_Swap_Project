import Link from "next/link";
import { ArrowRight, BookOpen, Flag, LockKeyhole, ShieldCheck } from "lucide-react";

const helpOptions = [
  {
    title: "Account and password access",
    description: "Password reset and verification emails are not configured for this deployment. The instance operator must provide the generated token or arrange account assistance.",
    href: "/faqs#account-access",
    label: "Account access FAQ",
    icon: LockKeyhole,
  },
  {
    title: "Safety concern or member report",
    description: "The report action is available from the Reviews flow after a completed exchange. Reports are stored for the instance operator; there is no in-app moderation queue or response-time commitment.",
    href: "/faqs#reporting",
    label: "Reporting information",
    icon: ShieldCheck,
  },
  {
    title: "Privacy question",
    description: "Review what profile and contact information is visible, and manage the available privacy settings from your account.",
    href: "/privacy-policy",
    label: "Privacy Policy",
    icon: LockKeyhole,
  },
  {
    title: "Using SkillSwap",
    description: "Find answers about skill exchanges, sessions, notifications, and learning progress.",
    href: "/faqs",
    label: "Frequently asked questions",
    icon: BookOpen,
  },
];

export default function ContactPage() {
  return (
    <main className="mx-auto max-w-5xl px-4 py-16 text-slate-800 sm:px-6 lg:px-8">
      <header className="max-w-3xl">
        <p className="text-sm font-semibold uppercase tracking-[0.16em] text-indigo-600">Contact</p>
        <h1 className="mt-4 text-4xl font-bold tracking-tight text-slate-900">Get help with SkillSwap</h1>
        <p className="mt-4 text-base leading-7 text-slate-600">
          Choose the topic that best matches your question. This page provides the help currently available in the app and explains how to reach the operator when a request needs direct assistance.
        </p>
      </header>

      <section className="mt-8 border-l-4 border-amber-500 bg-amber-50 p-5" aria-labelledby="direct-support-heading">
        <h2 id="direct-support-heading" className="text-lg font-semibold text-slate-900">Direct support contact</h2>
        <p className="mt-2 text-sm leading-6 text-slate-700">
          A public support email address and in-app support inbox have not been configured for this deployment. Contact the person or team that operates your SkillSwap instance using the support channel they provided. Do not send passwords, reset tokens, or other credentials in a support request.
        </p>
      </section>

      <section className="mt-10" aria-labelledby="help-options-heading">
        <h2 id="help-options-heading" className="text-2xl font-semibold text-slate-900">Choose a help topic</h2>
        <div className="mt-5 divide-y divide-slate-200 border-y border-slate-200">
          {helpOptions.map(({ title, description, href, label, icon: Icon }) => (
            <article key={title} className="flex flex-col gap-3 py-5 sm:flex-row sm:items-start sm:justify-between">
              <div className="flex gap-3">
                <Icon className="mt-1 h-5 w-5 shrink-0 text-indigo-700" aria-hidden="true" />
                <div>
                  <h3 className="font-semibold text-slate-900">{title}</h3>
                  <p className="mt-1 max-w-2xl text-sm leading-6 text-slate-600">{description}</p>
                </div>
              </div>
              <Link href={href} className="inline-flex shrink-0 items-center gap-1 text-sm font-medium text-indigo-700 hover:text-indigo-900">
                {label}<ArrowRight className="h-4 w-4" />
              </Link>
            </article>
          ))}
        </div>
      </section>

      <section className="mt-10 rounded-lg bg-slate-50 p-5">
        <div className="flex items-start gap-3">
          <Flag className="mt-1 h-5 w-5 shrink-0 text-slate-700" aria-hidden="true" />
          <div>
            <h2 className="font-semibold text-slate-900">Immediate danger</h2>
            <p className="mt-2 text-sm leading-6 text-slate-700">SkillSwap is not an emergency service. If you or someone else is in immediate danger, contact local emergency services first.</p>
            <Link href="/safety-center" className="mt-3 inline-flex items-center gap-1 text-sm font-medium text-indigo-700 hover:text-indigo-900">Visit the Safety Center <ArrowRight className="h-4 w-4" /></Link>
          </div>
        </div>
      </section>
    </main>
  );
}
