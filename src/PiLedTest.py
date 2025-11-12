import RPi.GPIO as GPIO #import RPi.GPIO module
from time import sleep

# System imports
import socket
import time


# Local imports

#from ..hal import hal_dc_motor as dc_motor


from hal import hal_led as led
from hal import hal_lcd as LCD
from hal import hal_dc_motor as dc_motor
from hal import hal_buzzer as buzzer
from hal import hal_servo as servo
from hal import hal_input_switch as switch
import version as ver

def blink_led():
    start_time = 0
    elapsed_time = 0
    led.init()
    switch.init()
    while True: 
        if switch.read_slide_switch() == 1:
            led.set_output(0, 1)
            sleep(0.1)
            led.set_output(0,0)
            sleep(0.1)
            start_time = 0
            elapsed_time = 0
        else:
        
            if start_time == 0: 
                start_time = time.time()
            elapsed_time = time.time() - start_time
            if elapsed_time < 5: 
                led.set_output(0, 1)
                sleep(0.05)
                led.set_output(0,0)
                sleep(0.05)
            else: 
                led.set_output(0, 0)

def main():
    blink_led()

if __name__ == "__main__":
    main()