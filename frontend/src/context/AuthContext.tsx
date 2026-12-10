import { createContext, useContext, useEffect, useState } from 'react';
import type { ReactNode } from 'react';

export const url = "http://127.0.0.1:8000";
export const key = "sift_access_token"

export interface User {
    id: string;
    username: string;
    email: string;
}

interface AuthContextValue {
    user: User | null;
    token: string | null;
    isLoading: boolean;
    login: (newToken: string, newUser: User) => void;
    logout: () => void;
    setUser: (user: User | null) => void;
}

const AuthContext = createContext<AuthContextValue | undefined>(undefined);

export const AuthProvider = ({ children } : { children: ReactNode }) => {
    const [token, setToken] = useState<string|null>(() => localStorage.getItem(key));
    const [user, setUser] = useState<User|null>(null);
    // load ONLY when token actually exists so that protected routes wait for
    // fastapi validation instead of flashing a redirect
    const [isLoading, setIsLoading] = useState<boolean>(() => Boolean(localStorage.getItem(key)));

    useEffect(() => {
        if(!token) {
            setUser(null);
            setIsLoading(false);
            return;
        }
        const fetchCurrUser = async() => {
            try {
                const response = await fetch(`${url}/users/me`, {
                    headers: {
                        Authorization: `Bearer ${token}`,
                    },
                });
                
                // clean out expired or invalid tokens from localStorage
                // this way, the app cleanly resets to logged out state
                if(!response.ok) {
                    localStorage.removeItem(key);
                    setToken(null);
                    setUser(null);
                    return;
                }
                const data: User = await response.json();
                setUser(data);
            } catch {
                setUser(null);
            } finally {
                setIsLoading(false);
            }
        };
        fetchCurrUser();
    }, [token]);

    const logout = () => {
        localStorage.removeItem(key);
        setToken(null);
        setUser(null);
    };

    const login = (newToken: string, newUser: User) => {
        localStorage.setItem(key, newToken);
        setUser(newUser);
        setToken(newToken);
    };

    return (
        <AuthContext.Provider
            value={{ user, token, isLoading, login, logout, setUser }}
        >
            {children}
        </AuthContext.Provider>
    );
};

export const useAuth = (): AuthContextValue => {
    const context = useContext(AuthContext);
    if (context === undefined) throw new Error("Error: useAuth must be used within an AuthProvider.");
    return context;
};