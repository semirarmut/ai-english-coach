
"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";

export default function Navbar() {
    const pathname = usePathname();

    const links = [
        { href: "/", label: "Vocabulary" },
        { href: "/grammar", label: "Grammar" },
        { href: "/practice", label: "Practice" },
        { href: "/progress", label: "Progress" },
    ];

    return (
        <nav className="mt-8 flex justify-center gap-8 border-b border-slate-200 pb-4">
            {links.map((link) => {
                const isActive = pathname === link.href;

                return (
                    <Link
                        key={link.href}
                        href={link.href}
                        className={
                            isActive
                                ? "font-semibold text-blue-600"
                                : "text-slate-500 hover:text-slate-900"
                        }
                    >
                        {link.label}
                    </Link>
                );
            })}
        </nav>
    );
}
