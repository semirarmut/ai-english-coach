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
        <section className="rounded-xl border border-gray-200 bg-white p-5 shadow-sm">
            <div className="mb-3 flex items-center gap-2">
                {icon}
                <h3 className="text-lg font-semibold">{title}</h3>
            </div>

            {children}
        </section>
    );
}