"""Pengendali PID sederhana untuk kecepatan motor (low level control)."""


class PID:
    def __init__(self, kp, ki, kd, out_min=-100.0, out_max=100.0):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.out_min = out_min
        self.out_max = out_max
        self.integral = 0.0
        self.prev_error = None

    def reset(self):
        self.integral = 0.0
        self.prev_error = None

    def update(self, setpoint, measurement, dt):
        """Hitung keluaran kendali untuk satu langkah waktu dt (detik)."""
        error = setpoint - measurement
        derivative = 0.0 if self.prev_error is None else (error - self.prev_error) / dt
        self.prev_error = error

        # Anti-windup (conditional integration / clamping):
        # integral hanya diperbarui bila keluaran belum jenuh, atau
        # bila error justru mengurangi kejenuhan.
        candidate = self.integral + error * dt
        raw = self.kp * error + self.ki * candidate + self.kd * derivative
        saturated_high = raw > self.out_max and error > 0
        saturated_low = raw < self.out_min and error < 0
        if not (saturated_high or saturated_low):
            self.integral = candidate

        output = self.kp * error + self.ki * self.integral + self.kd * derivative
        return max(self.out_min, min(self.out_max, output))
