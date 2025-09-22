'EOF'
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Speed (km/h) vs stopping distance (m)
speed = np.array([20, 30, 40, 50, 60, 70]).reshape(-1, 1)
stopping_distance = np.array([5, 9, 16, 25, 36, 49])

# Train model
model = LinearRegression()
model.fit(speed, stopping_distance)

# Predict for new speeds
new_speeds = np.array([[25], [55]])
predicted_distances = model.predict(new_speeds)
print("Predicted stopping distances for 25 and 55 km/h:", predicted_distances)

# Plot
plt.scatter(speed, stopping_distance, color='blue', label='Data')
plt.plot(speed, model.predict(speed), color='red', label='Model')
plt.xlabel('Speed (km/h)')
plt.ylabel('Stopping Distance (m)')
plt.title('Car Speed vs Stopping Distance')
plt.legend()
plt.show()
EOF
