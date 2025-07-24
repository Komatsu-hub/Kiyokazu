from etrobo_python import ColorSensor, ETRobo, Motor

class LineTracer(object):
    def __call__(
        self,
        right_motor: Motor,
        left_motor: Motor,
        color_sensor: ColorSensor,
    ) -> None:
        brightness = color_sensor.get_brightness()

        if brightness > 20.0:
            right_motor.set_power(50)
            left_motor.set_power(20)
        else:
            right_motor.set_power(20)
            left_motor.set_power(50)
            

(ETRobo(backend='simulator')
 .add_device('right_motor', device_type='motor', port='B')
 .add_device('left_motor', device_type='motor', port='C')
 .add_device('color_sensor', device_type='color_sensor', port='2')
 .add_handler(LineTracer())
 .dispatch(interval=0.01, course='left'))