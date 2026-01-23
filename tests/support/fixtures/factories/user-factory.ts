import { faker } from '@faker-js/faker';

export class UserFactory {
    private createdUsers: string[] = [];

    async createUser(overrides = {}) {
        // Note: Adjust field names to match your Django User model
        const user = {
            email: faker.internet.email(),
            name: faker.person.fullName(),
            password: faker.internet.password({ length: 12 }),
            ...overrides,
        };

        // API call to create user
        // Ensure API_URL is set in .env
        const response = await fetch(`${process.env.API_URL}/users`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(user),
        });

        if (!response.ok) {
            // Ideally verify if the endpoint exists first or handle 404/500
            // This is a template, may require adjustment to actual API
            console.warn(`Failed to create user: ${response.status} ${response.statusText}`);
        }

        try {
            const created = await response.json();
            // Assuming the response returns the created user object with an ID
            if (created && created.id) {
                this.createdUsers.push(created.id);
            }
            return created;
        } catch (e) {
            return user; // Fallback if API hasn't been implemented yet
        }
    }

    async cleanup() {
        // Delete all created users
        if (!process.env.API_URL) return;

        for (const userId of this.createdUsers) {
            await fetch(`${process.env.API_URL}/users/${userId}`, {
                method: 'DELETE',
            });
        }
        this.createdUsers = [];
    }
}
