import type { CapacitorConfig } from '@capacitor/cli';

const config: CapacitorConfig = {
    appId: 'com.marketonline.app',
    appName: 'Marketplace RDC',
    webDir: 'out',
    server: {
        androidScheme: 'https',
        iosScheme: 'https',
    },
    plugins: {
        // Plugin configurations will be added here
    },
};

export default config;
