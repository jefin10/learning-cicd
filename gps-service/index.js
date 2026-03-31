
const express = require('express');
const app = express();

const PORT = 3000;

// Example: Your classroom coordinates
const location = {
  latitude: 10.8505,
  longitude: 76.2711,
  room: "ECE classroom"
};

app.get('/location', (req, res) => {
  res.json(location);
});

app.get('/health', (req, res) => {
  res.send("OK");
});

app.listen(PORT, () => {
  console.log(`Server running on port ${PORT}`);
});
const client = require('prom-client');

const collectDefaultMetrics = client.collectDefaultMetrics;
collectDefaultMetrics();

app.get('/metrics', async (req, res) => {
  res.set('Content-Type', client.register.contentType);
  res.end(await client.register.metrics());
});
