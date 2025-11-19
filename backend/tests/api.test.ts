import request from 'supertest';
import express from 'express';

const app = express();
app.get('/api/accounts', (req, res) => {
    res.json([
        { id: 1, name: 'Savings Account', balance: 5000 },
        { id: 2, name: 'Checking Account', balance: 1200 },
    ]);
});


describe('GET /api/accounts', () => {
    it('should return a list of accounts', async () => {
        const res = await request(app).get('/api/accounts');
        expect(res.statusCode).toEqual(200);
        expect(res.body).toBeInstanceOf(Array);
    });
});
