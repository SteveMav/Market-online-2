import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import { RegisterForm } from '../RegisterForm';
import * as useAuthHook from '@/hooks/useAuth'; // Use * import to spy on exports
import { vi, describe, it, expect, beforeEach } from 'vitest';

// Mock the entire module, but we will override implementation in tests
vi.mock('@/hooks/useAuth', () => ({
    useAuth: vi.fn(),
}));

describe('RegisterForm', () => {
    const mockRegister = vi.fn();
    const mockActivate = vi.fn();

    beforeEach(() => {
        vi.clearAllMocks();
        (useAuthHook.useAuth as any).mockReturnValue({
            register: mockRegister,
            activate: mockActivate,
            isLoading: false,
            error: null
        });
    });

    it('renders all form fields', () => {
        render(<RegisterForm />);
        expect(screen.getByPlaceholderText('johndoe')).toBeDefined();
        expect(screen.getByPlaceholderText('name@example.com')).toBeDefined();
        expect(screen.getByPlaceholderText('+243...')).toBeDefined();
        expect(screen.getByPlaceholderText('+243...')).toBeDefined();
        expect(screen.getByLabelText('Password')).toBeDefined();
        expect(screen.getByLabelText('Confirm Password')).toBeDefined();
        expect(screen.getByText('Sign Up')).toBeDefined();
    });

    it('shows error when submitting empty form', () => {
        render(<RegisterForm />);
        fireEvent.click(screen.getByText('Sign Up'));
        expect(screen.getByText('All fields are required')).toBeDefined();
    });

    it('calls register function with correct data', async () => {
        mockRegister.mockResolvedValue({}); // Success

        render(<RegisterForm />);

        fireEvent.change(screen.getByPlaceholderText('johndoe'), { target: { value: 'testuser' } });
        fireEvent.change(screen.getByPlaceholderText('name@example.com'), { target: { value: 'test@example.com' } });
        fireEvent.change(screen.getByPlaceholderText('+243...'), { target: { value: '+243999999999' } });
        fireEvent.change(screen.getByPlaceholderText('+243...'), { target: { value: '+243999999999' } });
        fireEvent.change(screen.getByLabelText('Password'), { target: { value: 'password123' } });
        fireEvent.change(screen.getByLabelText('Confirm Password'), { target: { value: 'password123' } });

        fireEvent.click(screen.getByText('Sign Up'));

        await waitFor(() => {
            expect(mockRegister).toHaveBeenCalledWith({
                username: 'testuser',
                email: 'test@example.com',
                phoneNumber: '+243999999999',
                password: 'password123',
                re_password: 'password123',
                role: 'buyer' // Default role should be always buyer without selection
            });
        });
    });

    it('does NOT show role selection options', () => {
        render(<RegisterForm />);
        expect(screen.queryByText('I am a...')).toBeNull();
        expect(screen.queryByText('seller')).toBeNull();
        expect(screen.queryByText('courier')).toBeNull();
    });

    it('shows OTP dialog after successful registration', async () => {
        mockRegister.mockResolvedValue({});

        render(<RegisterForm />);

        fireEvent.change(screen.getByPlaceholderText('johndoe'), { target: { value: 'testuser' } });
        fireEvent.change(screen.getByPlaceholderText('name@example.com'), { target: { value: 'test@example.com' } });
        fireEvent.change(screen.getByPlaceholderText('+243...'), { target: { value: '+243999999999' } });
        fireEvent.change(screen.getByPlaceholderText('name@example.com'), { target: { value: 'test@example.com' } });
        fireEvent.change(screen.getByPlaceholderText('+243...'), { target: { value: '+243999999999' } });
        fireEvent.change(screen.getByLabelText('Password'), { target: { value: 'password123' } });
        fireEvent.change(screen.getByLabelText('Confirm Password'), { target: { value: 'password123' } });

        fireEvent.click(screen.getByText('Sign Up'));

        await waitFor(() => {
            expect(screen.getByText('Verify Your Account')).toBeDefined();
        });
    });
});
