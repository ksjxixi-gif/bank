import express from 'express';
import cors from 'cors';
import morgan from 'morgan';
import axios from 'axios';

const app = express();
const port = process.env.PORT || 8000;

// Middleware
app.use(cors());
app.use(morgan('dev'));
app.use(express.json());

// Mock banking routes
app.get('/api/accounts', (req, res) => {
    res.json([
        { id: 1, name: 'Savings Account', balance: 5000 },
        { id: 2, name: 'Checking Account', balance: 1200 },
    ]);
});

app.get('/api/transactions', (req, res) => {
    res.json([
        { id: 1, date: '2023-11-20', description: 'Groceries', amount: -75.5 },
        { id: 2, date: '2023-11-19', description: 'Salary', amount: 3000 },
    ]);
});

// Proxy routes to ML service
app.post('/api/inference/text', async (req, res) => {
    try {
        const response = await axios.post('http://ml-service:9000/api/inference/text', req.body);
        res.json(response.data);
    } catch (error) {
        res.status(500).json({ error: 'Error proxying to ML service' });
    }
});

app.post('/api/inference/speech', async (req, res) => {
    try {
        const response = await axios.post('http://ml-service:9000/api/inference/speech', req.body, {
            headers: {
                'Content-Type': req.headers['content-type'],
            },
        });
        res.json(response.data);
    } catch (error) {
        res.status(500).json({ error: 'Error proxying to ML service' });
    }
});


app.listen(port, () => {
    console.log(`Backend server is running on http://localhost:${port}`);
});
