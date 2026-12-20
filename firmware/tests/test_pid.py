from pid import PID


def test_proportional_only():
    pid = PID(kp=2.0, ki=0.0, kd=0.0)
    assert pid.update(setpoint=10.0, measurement=4.0, dt=0.1) == 12.0


def test_output_saturation():
    pid = PID(kp=100.0, ki=0.0, kd=0.0, out_min=-50.0, out_max=50.0)
    assert pid.update(10.0, 0.0, 0.1) == 50.0
    assert pid.update(-10.0, 0.0, 0.1) == -50.0


def test_step_response_converges():
    """Plant orde-1 sederhana: motor harus mencapai setpoint (respon step)."""
    pid = PID(kp=2.0, ki=1.0, kd=0.0, out_min=-100.0, out_max=100.0)
    speed, dt = 0.0, 0.01
    for _ in range(2000):
        u = pid.update(50.0, speed, dt)
        speed += (u - speed) * dt  # dinamika motor: tau = 1 s
    assert abs(speed - 50.0) < 1.0


def test_anti_windup_integrator_tidak_membengkak():
    pid = PID(kp=1.0, ki=1.0, kd=0.0, out_min=-10.0, out_max=10.0)
    for _ in range(100):  # error besar terus-menerus -> keluaran jenuh
        pid.update(100.0, 0.0, 0.1)
    assert abs(pid.ki * pid.integral) <= 10.0


def test_anti_windup_pemulihan_cepat():
    pid = PID(kp=1.0, ki=1.0, kd=0.0, out_min=-10.0, out_max=10.0)
    for _ in range(100):
        pid.update(100.0, 0.0, 0.1)
    # setelah target tercapai (error = 0), keluaran harus segera turun
    assert abs(pid.update(100.0, 100.0, 0.1)) < 1.0
