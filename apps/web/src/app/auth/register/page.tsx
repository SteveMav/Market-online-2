'use client';

import { RegisterForm } from '@/components/auth/RegisterForm';
import React from 'react';

export default function RegisterPage() {
    return (
        <main className="min-h-screen flex items-center justify-center p-4 bg-zinc-50 dark:bg-black bg-[radial-gradient(ellipse_at_top,_var(--tw-gradient-stops))] from-blue-100 via-zinc-100 to-zinc-50 dark:from-zinc-900 dark:via-black dark:to-black">
            <RegisterForm />
        </main>
    );
}
