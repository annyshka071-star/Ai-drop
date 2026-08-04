import type { Config } from 'tailwindcss';
const config: Config = { content: ['./app/**/*.{ts,tsx}', './components/**/*.{ts,tsx}'], theme: { extend: { colors: { ink: '#0b1020', brand: '#6d5dfc', aqua: '#00d4ff' }, boxShadow: { glow: '0 24px 80px rgba(109,93,252,.28)' } } }, plugins: [] };
export default config;
