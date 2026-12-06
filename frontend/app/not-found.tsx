import Link from "next/link";
import { ArrowLeft, Compass, Home, Search } from "lucide-react";
import { Button } from "@/components/ui/Button";

export default function NotFoundPage() {
  return (
    <main className="mx-auto flex min-h-[65vh] max-w-3xl flex-col items-center justify-center px-5 py-16 text-center">
      <p className="text-sm font-semibold uppercase tracking-[0.16em] text-indigo-700">404 · Page not found</p>
      <h1 className="mt-4 text-4xl font-bold tracking-tight text-slate-900">This page isn’t here</h1>
      <p className="mt-4 max-w-xl text-base leading-7 text-slate-600">
        The link may be outdated, or the page may have moved. You can return to SkillSwap or continue exploring people and skills.
      </p>
      <div className="mt-8 flex flex-wrap justify-center gap-3">
        <Link href="/">
          <Button variant="primary"><Home className="mr-2 h-4 w-4" />Home</Button>
        </Link>
        <Link href="/explore">
          <Button variant="outline"><Search className="mr-2 h-4 w-4" />Explore skills</Button>
        </Link>
        <Link href="/contact">
          <Button variant="ghost"><Compass className="mr-2 h-4 w-4" />Help</Button>
        </Link>
      </div>
      <Link href="/" className="mt-8 inline-flex items-center gap-2 text-sm font-medium text-slate-600 hover:text-slate-900">
        <ArrowLeft className="h-4 w-4" />Back to SkillSwap
      </Link>
    </main>
  );
}
