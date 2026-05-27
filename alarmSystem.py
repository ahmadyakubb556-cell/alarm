from tkinter import *
from PIL import Image, ImageTk
from clockwise import ClockWise
import pygame
import time

class Alarm:
    def __init__(self,window,alarm_second,alarm_minute,alarm_hour,alarm_ampm):

        """declear the values for her object then don't confuse computer about many alarm i can use many alarm"""
        self.window = window
        self.alarm_second = alarm_second
        self.alarm_minute = alarm_minute
        self.alarm_hour = alarm_hour
        self.alarm_ampm = alarm_ampm


        self.clock = Canvas(self.window,width=500,height=500,bg="white")

        self.clock.pack()

        self.img = Image.open(r"I:\1. music\pythonProject\alarm\alarm_clock_frame.png")
        self.img = self.img.resize((366, 419))
        self.analog_clock_photo = ImageTk.PhotoImage(self.img)
        self.clock.create_image(250, 250, image=self.analog_clock_photo)

        """add 3 hands (hour,minute,hour) in clockwise (to learn about clockwise class your can see my python project 5 Clock i chenge some of this for alarm) i add alarm time for stop all like rotating after play alarm sound"""
        self.hour = ClockWise(self.clock,"hour","rectengular",[250,180,240,250,250,270,260,250],"#000000",0)#canvas,title,shape,cordinate,color,width
        self.minute = ClockWise(self.clock,"minute","rectengular",[250,160,245,250,250,275,255,250],"#0000FF",0)#canvas,title,shape,cordinate,color,width
        self.second = ClockWise(self.clock,"second","line",[250,140,250,280],"#FF0000",2)#canvas,title,shape,cordinate,color,width

        """add some empty text for degital clock and her AmPm and reminining time beetween now time and alarm time with shadow efect"""
        self.shadow = self.clock.create_text(252, 182,text="",fill="black",font=("Arial", 20, "bold"))
        self.digital_clock = self.clock.create_text(250, 180,text="",fill="#FFFFFF",font=("Arial", 20,"bold"))

        self.shadowAmPm = self.clock.create_text(252, 212,text="",fill="black",font=("Arial", 20, "bold"))
        self.digital_clockAmPm = self.clock.create_text(250, 210,text="",fill="#FFFFFF",font=("Arial", 20,"bold"))

        self.shadow_remaining = self.clock.create_text(252, 322,text="",fill="black",font=("Arial", 20, "bold"))
        self.digital_clock_remaining = self.clock.create_text(250, 320,text="",fill="#FFFFFF",font=("Arial", 20,"bold"))

        """ready sound system and declear the sound file path"""
        
        pygame.mixer.init()
        self.alarm_sound = r"I:\1. music\pythonProject\alarm\alarm_sound.mp3"

    def Active(self):

        """active 3 hand rotation"""
        self.hour.Active([250,250])
        self.minute.Active([250,250])
        self.second.Active([250,250])

        """use recursion for some work :"""
        """1:degital clock recursion"""
        """2:clock AmPm recursion"""
        """3:time remaining beetween alarm time and now time recursion"""
        def updateTime():

            """1:degital clock recursion"""
            nowTime = time.strftime("%I:%M", time.localtime())
            self.clock.itemconfig(self.digital_clock, text=nowTime)
            self.clock.itemconfig(self.shadow, text=nowTime)


            """2:clock AmPm recursion"""
            ampm = time.strftime("%p", time.localtime())
            self.clock.itemconfig(self.digital_clockAmPm, text=ampm)
            self.clock.itemconfig(self.shadowAmPm, text=ampm)

            """3:time remaining beetween alarm time and now time recursion"""

            """convert now hour and minute by second then sum hour and minute and second for easy to  remaining time calculate to find full detail in second we don't convert 12 hour time system we will convert 24 hour time system """

            """1 minute in 60 second to convert minute to second multiply minute by 60"""
            """1 hour in 60 minute to convert hour to minute multiply hour by 60"""
            """1 minute in 60 second to convert minute to second multiply minute by 60"""
            """for convert hour to minute hour multiply by 60 then multiply by 60 or hour multily by 3600"""
            """then sum converted hour and minute and sum thos two by second"""

            main_time = ((time.localtime().tm_hour) * 3600) + ((time.localtime().tm_min) * 60) + time.localtime().tm_sec

            """convert alarm hour and minute by second then sum hour and minute and second for easy to  remaining time calculate"""

            """convert 12 hour to 24 hour by use AmPm to qualitative equality by now time"""
            """24 hour start to night 12(00:00) to next night 11(59:59)"""
            """12 hour : AM start :                   to night 12(00:00) to the morning on that day 11(59:59)"""
            """          PM start : to the morning on that day 12(00:00) to the night on that day   11(59:59)"""


            """in 12 hour : system AM and 12
               in 24 hour : 0"""
            
            """in 12 hour : system AM and other number
               in 24 hour : other number"""
            
            """in 12 hour : system PM and 12
               in 24 hour : 12"""
            
            """in 12 hour : system PM and other number
               in 24 hour : other number + 12"""
            

            if self.alarm_ampm=="AM":
                main_alarm_24_hour = 0 if self.alarm_hour==12 else self.alarm_hour
            else:
                main_alarm_24_hour=12 if self.alarm_hour==12 else self.alarm_hour+12


            """1 minute in 60 second to convert minute to second multiply minute by 60"""
            """1 hour in 60 minute to convert hour to minute multiply hour by 60"""
            """1 minute in 60 second to convert minute to second multiply minute by 60"""
            """for convert hour to minute hour multiply by 60 then multiply by 60 or hour multily by 3600"""
            """then sum converted hour and minute and sum thos two by second"""

            main_alarm_time = (main_alarm_24_hour * 3600) + (self.alarm_minute * 60) + self.alarm_second


            """when we have alarm time and now time value as second now we find remaining second value by minus main alarm time with main time"""
            remaining_time = main_alarm_time-main_time

            """but when you set alarm on tomorrow it's not work it's show nagitive so solution this problem we see if remaining time are nagitive (remaining_time < 0) add 24 hour as second(24*3600) to remaining"""
            if remaining_time<0:
                remaining_time+=24*3600


            """when i remained the time beetween alarm time and now time we are convert second to hour and minute"""
            """we will devide remaining second time by 3600 and the (with out claculate float number just other of float number) value count as hour"""         
            """we will devide module (of remaining second time by 3600) by 60 and the (with out claculate float number just other of float number) value count as minute"""   
            """we will module (module of remaining second time by 3600) by 60 and the (with out claculate float number just other of float number) value count as second"""    

            remaining_time_hour = remaining_time // 3600
            remaining_time_minute = (remaining_time % 3600) // 60
            remaining_time_second = (remaining_time % 3600) % 60

            """convert into one string we want just valuable parts in thos three"""
            
            remaining_time_hour_str = '' if remaining_time_hour == 0 else str(remaining_time_hour)
            remaining_time_minute_str = '' if remaining_time_minute == 0 else str(remaining_time_minute)
            remaining_time_second_str = '' if remaining_time_second == 0 else str(remaining_time_second)

            new_remaining_time = f"{remaining_time_hour_str}{':' if remaining_time_hour_str != '' else ''}{remaining_time_minute_str}{':' if remaining_time_minute_str != '' else ''}{remaining_time_second_str}"

            """show remaining time string"""
            self.clock.itemconfig(self.shadow_remaining, text=new_remaining_time,fill="white" if remaining_time < 11 else "black")
            self.clock.itemconfig(self.digital_clock_remaining,text=new_remaining_time,fill="#FF0000" if remaining_time < 11 else "#FFFFFF")

            """when remaining time are end i mean 0 then start alarm"""
            if remaining_time == 0:
                pygame.mixer.music.load(self.alarm_sound)
                pygame.mixer.music.play()

            self.second.remaining_time = remaining_time-1
            self.minute.remaining_time = remaining_time-1
            self.hour.remaining_time = remaining_time-1

            """when remining time are not end all of three recusction are not end"""
            if remaining_time != 0:
                self.window.after(1000, updateTime)

        updateTime()


 
 