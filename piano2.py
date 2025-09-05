import pygame.mixer
import RPi.GPIO as GPIO
import signal
import os

pygame.mixer.pre_init(channels=7, buffer=1024)
pygame.mixer.init()

aa=pygame.mixer.Sound("/home/pi/main/1.wav")
bb=pygame.mixer.Sound("/home/pi/main/2.wav")
cc=pygame.mixer.Sound("/home/pi/main/3.wav")
dd=pygame.mixer.Sound("/home/pi/main/4.wav")
ee=pygame.mixer.Sound("/home/pi/main/5.wav")

channelA=pygame.mixer.Channel(0)
channelB=pygame.mixer.Channel(1)
channelC=pygame.mixer.Channel(2)
channelD=pygame.mixer.Channel(3)
channelE=pygame.mixer.Channel(4)

GPIO.setmode(GPIO.BCM)
GPIO.setup(17,GPIO.IN)
GPIO.setup(18,GPIO.IN)
GPIO.setup(22,GPIO.IN)
GPIO.setup(23,GPIO.IN)
GPIO.setup(24,GPIO.IN)
note=[]
last=[]

while True:

    if GPIO.input(17)==0:
        note+=['a']
    if GPIO.input(18)==0:
        note+=['b']
    if GPIO.input(22)==0:
        note+=['c']
    if GPIO.input(23)==0:
        note+=['d']
    if GPIO.input(24)==0:
        note+=['e']
    if note!=last:
        if 'a' in note and 'a' not in last:
            channelA.play(aa)
        if 'b' in note and 'b' not in last:
            channelB.play(bb)
        if 'c' in note and 'c' not in last:
            channelC.play(cc)
        if 'd' in note and 'd' not in last:
            channelD.play(dd)
        if 'e' in note and 'e' not in last:
            channelE.play(ee)
        last=note
        note=[]
