import { ReactNode } from "react";

interface SectionCardProps {
    title: string;
    icon: ReactNode;
    children: ReactNode;
}

export default function SectionCard({
    title,
    icon,
    children,
}: SectionCardProps) {
    return (
        <section className="rounded-xl border border-slate-200 bg-white/90  p-5 shadow-lg transition-all duration-300 hover:shadow-xl">
            <div className="mb-3 flex items-center gap-2">
                {icon}
                <h3 className="text-lg font-semibold text-slate-900">{title}</h3>
            </div>

            <div className="text-slate-700 leading-relaxed">
                {children}
            </div>
        </section>
    );
}