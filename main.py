import subprocess
import os
from threading import Thread
import signal
import RPi.GPIO as GPIO

GPIO.setmode(GPIO.BCM)
GPIO.setup(17,GPIO.IN)
GPIO.setup(18,GPIO.IN)
GPIO.setup(22,GPIO.IN)
GPIO.setup(23,GPIO.IN)
GPIO.setup(24,GPIO.IN)



def f():
        
        while True:
                if GPIO.input(17)==0:
                        do0 = subprocess.Popen(['aplay', '/home/pi/main/1.wav'])
                        while True:
                                if GPIO.input(17)==0:
                                        break

def g():
        
        while True:
                if GPIO.input(18)==0:
                        do1 = subprocess.Popen(['aplay', '/home/pi/main/2.wav'])
                        while True:
                                if GPIO.input(18)=1:
                                        break
	

def h():
        
        while True:
                if GPIO.input(22)==0:
                        do3 = subprocess.Popen(['aplay', '/home/pi/main/3.wav'])
                        while True:
                                if GPIO.input(22)==1:
                                        break

def i():
        
        while True:
                if GPIO.input(23)==0:
                        do4 = subprocess.Popen(['aplay', '/home/pi/main/4.wav'])
                        while True:
                                if GPIO.input(23)==1:
                                        break
def j():
        
        while True:
                if GPIO.input(24)==0:
                        do5 = subprocess.Popen(['aplay', '/home/pi/main/5.wav'])
                        while True:
                                if GPIO.input(24)==1:
                                        break
	
Thread(target=f).start()
Thread(target=g).start()
Thread(target=h).start()
Thread(target=i).start()
Thread(target=j).start()
