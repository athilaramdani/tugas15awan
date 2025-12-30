const express = require('express');
const os = require('os');
const app = express();
const port = 3000;

// Middleware to log requests
app.use((req, res, next) => {
    console.log(`[${new Date().toISOString()}] Request handled by ${os.hostname()}`);
    next();
});

// Middleware to serve static files for the UI
app.use(express.static('public'));

app.get('/api', (req, res) => {
    // Artificial delay to simulate processing if needed (optional)
    // const start = Date.now();
    // while (Date.now() - start < 100) {} 

    res.json({
        message: 'Hello from Scalable App!',
        instanceId: os.hostname(),
        timestamp: new Date().toISOString()
    });
});

app.get('/heavy', (req, res) => {
    // Simulating CPU intensive task
    let j = 0;
    for(let i=0; i < 50000000; i++) {
        j += i;
    }
    res.json({
        message: 'Heavy task completed',
        instanceId: os.hostname(),
        result: j
    });
});

app.listen(port, () => {
    console.log(`App listening on port ${port} - Instance: ${os.hostname()}`);
});
