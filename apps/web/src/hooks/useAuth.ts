import { useState } from 'react';
import { RegisterPayload } from '../types/auth';

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1';

export const useAuth = () => {
    const [isLoading, setIsLoading] = useState(false);
    const [error, setError] = useState<string | null>(null);

    const register = async (data: RegisterPayload) => {
        setIsLoading(true);
        setError(null);
        try {
            const response = await fetch(`${API_URL}/auth/registration-request/`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(data),
            });

            if (!response.ok) {
                const errorData = await response.json();
                // Handle Djoser error format (usually object with field errors)
                const errorMessage = Object.values(errorData).flat().join(', ') || 'Registration failed';
                throw new Error(errorMessage);
            }

            return await response.json();
        } catch (err: any) {
            setError(err.message || 'An unexpected error occurred');
            throw err;
        } finally {
            setIsLoading(false);
        }
    };

    const activate = async (email: string, otp: string) => {
        setIsLoading(true);
        setError(null);
        try {
            const response = await fetch(`${API_URL}/auth/users/activation/`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ email, otp }),
            });

            if (!response.ok) {
                const errorData = await response.json();
                throw new Error(errorData.error || 'Activation failed');
            }

            return await response.json();
        } catch (err: any) {
            setError(err.message || 'Activation failed');
            throw err;
        } finally {
            setIsLoading(false);
        }
    };

    return { register, activate, isLoading, error };
};
