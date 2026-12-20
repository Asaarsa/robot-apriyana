"""Pengendali PID sederhana untuk kecepatan motor (low level control)."""


class PID:
    def __init__(self, kp, ki, kd):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.integral = 0.0
        self.prev_error = None

    def reset(self):
        self.integral = 0.0
        self.prev_error = None

    def update(self, setpoint, measurement, dt):
        """Hitung keluaran kendali untuk satu langkah waktu dt (detik)."""
        error = setpoint - measurement
        self.integral += error * dt
        derivative = 0.0 if self.prev_error is None else (error - self.prev_error) / dt
        self.prev_error = error
        return self.kp * error + self.ki * self.integral + self.kd * derivative
