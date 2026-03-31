const express = require("express");
const bodyParser = require("body-parser");

const app = express();
app.use(bodyParser.json());

let model = {
  slope: 0,
  intercept: 0,
  trained: false
};

// Train endpoint
app.post("/train", (req, res) => {
  const { x, y } = req.body;

  if (!x || !y || x.length !== y.length) {
    return res.status(400).json({ error: "Invalid training data" });
  }

  const n = x.length;

  const meanX = x.reduce((a, b) => a + b, 0) / n;
  const meanY = y.reduce((a, b) => a + b, 0) / n;

  let numerator = 0;
  let denominator = 0;

  for (let i = 0; i < n; i++) {
    numerator += (x[i] - meanX) * (y[i] - meanY);
    denominator += (x[i] - meanX) ** 2;
  }

  model.slope = numerator / denominator;
  model.intercept = meanY - model.slope * meanX;
  model.trained = true;

  res.json({
    message: "Model trained successfully",
    slope: model.slope,
    intercept: model.intercept
  });
});

// Predict endpoint
app.post("/predict", (req, res) => {
  if (!model.trained) {
    return res.status(400).json({ error: "Model not trained" });
  }

  const { value } = req.body;

  const prediction = model.slope * value + model.intercept;

  res.json({
    input: value,
    prediction: prediction
  });
});

app.listen(3000, () => {
  console.log("Server running on port 3000");
});