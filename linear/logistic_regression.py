"""
Logistic Regression using Newton's Method

Implements binary logistic regression with Newton's method optimization
and visualizes the decision boundary.
"""

import numpy as np
import matplotlib.pyplot as plt

# Load training data
X_raw = np.loadtxt("./logisticX.csv", delimiter=",")
y     = np.loadtxt("./logisticY.csv", delimiter=",")

# Normalize features to zero mean and unit variance
mean = X_raw.mean(axis=0)
std  = X_raw.std(axis=0)
X_norm = (X_raw - mean) / std

# Add intercept term (column of ones)
m = X_norm.shape[0]
X = np.hstack([np.ones((m, 1)), X_norm])

def sigmoid(z):
    """Compute the sigmoid function: 1 / (1 + e^(-z))"""
    return 1.0 / (1.0 + np.exp(-z))

def log_likelihood(theta, X, y):
    """
    Compute log-likelihood for logistic regression.
    L(theta) = sum(y * log(h) + (1-y) * log(1-h))
    """
    h = sigmoid(X @ theta)
    return np.sum(y * np.log(h) + (1 - y) * np.log(1 - h))

def gradient(theta, X, y):
    """
    Compute gradient of log-likelihood.
    grad = X^T * (y - h)
    """
    h = sigmoid(X @ theta)
    return X.T @ (y - h)

def hessian(theta, X):
    """
    Compute Hessian matrix of log-likelihood.
    H = -X^T * diag(h * (1-h)) * X
    """
    h = sigmoid(X @ theta)
    W = h * (1 - h)
    return -(X.T * W) @ X

def newtons_method(X, y, tol=1e-9, max_iter=100):
    """
    Optimize logistic regression using Newton's method.
    
    Update rule: theta = theta - H^(-1) * grad
    Maximizes the log-likelihood function.
    
    Args:
        X: Feature matrix with intercept
        y: Binary labels
        tol: Convergence tolerance
        max_iter: Maximum iterations
    
    Returns:
        theta: Optimized parameters
    """
    theta = np.zeros(X.shape[1])

    for i in range(max_iter):
        grad = gradient(theta, X, y)
        H    = hessian(theta, X)
        delta = np.linalg.solve(H, grad)
        theta -= delta

        if np.linalg.norm(delta) < tol:
            print(f"Converged in {i+1} iterations.")
            break

    return theta

# Train the model
theta = newtons_method(X, y)

# Display results
print("\nFitted coefficients θ:")
print(f"  θ0 (intercept) = {theta[0]:.6f}")
print(f"  θ1             = {theta[1]:.6f}")
print(f"  θ2             = {theta[2]:.6f}")
print(f"\nFinal log-likelihood: {log_likelihood(theta, X, y):.6f}")

# Create visualization
fig, ax = plt.subplots(figsize=(7, 5))

# Separate data by class
idx0 = y == 0
idx1 = y == 1

# Plot training data
ax.scatter(X_norm[idx0, 0], X_norm[idx0, 1],
           marker="o", color="royalblue", label="y = 0", edgecolors="k", s=60)
ax.scatter(X_norm[idx1, 0], X_norm[idx1, 1],
           marker="^", color="tomato",    label="y = 1", edgecolors="k", s=60)

# Compute decision boundary: theta0 + theta1*x1 + theta2*x2 = 0
x1_vals = np.linspace(X_norm[:, 0].min() - 0.3, X_norm[:, 0].max() + 0.3, 200)
x2_vals = -(theta[0] + theta[1] * x1_vals) / theta[2]

ax.plot(x1_vals, x2_vals, "k-", linewidth=2, label="Decision boundary")

ax.set_xlabel("$x_1$ (normalised)")
ax.set_ylabel("$x_2$ (normalised)")
ax.set_title("Logistic Regression – Training Data & Decision Boundary")
ax.legend()
ax.grid(True, linestyle="--", alpha=0.4)

plt.tight_layout()
plt.savefig("decision_boundary.png", dpi=150)
plt.close()
print("\nPlot saved to decision_boundary.png")
