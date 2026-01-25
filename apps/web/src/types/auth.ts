export type UserRole = 'buyer' | 'seller' | 'courier' | 'admin';

export interface User {
    id: number;
    email: string;
    username: string;
    phoneNumber: string;
    role: UserRole;
    isVerified: boolean;
}

export interface RegisterPayload {
    email: string;
    password: string;
    username: string;
    phoneNumber: string;
    role?: UserRole;
    re_password?: string;
}
