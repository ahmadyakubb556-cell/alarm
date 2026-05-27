from tkinter import *
from alarmSystem import Alarm
window = Tk()

def create_alarm():
    def set_alarm():

        """convert string time to integer time to calculate"""
        alarm_second_int = int(alarm_second.get())
        alarm_minute_int = int(alarm_minute.get())
        alarm_hour_int = int(alarm_hour.get())
        alarm_ampm_str = str(alarm_ampm.get())
        
        """made main window for alarm frame and hand degital clock and remaining time"""
        
        alarm_window = Toplevel(new_window)
        new_alarm = Alarm(alarm_window,alarm_second_int,alarm_minute_int,alarm_hour_int,alarm_ampm_str)
        new_alarm.Active()

    """made a new window"""

    new_window = Toplevel(window)

    """made a frame to use grid in there"""

    set_alarm_time_frame = Frame(new_window)
    set_alarm_time_frame.pack()

    """made entry and colon"""
    alarm_hour = Entry(set_alarm_time_frame,width=2,font=("Arial",30,"bold"))
    alarm_hour.grid(row=0,column=0)

    colon_1 = Label(set_alarm_time_frame,text=":",font=("Arial",30,"bold"))
    colon_1.grid(row=0,column=1)

    alarm_minute = Entry(set_alarm_time_frame,width=2,font=("Arial",30,"bold"))
    alarm_minute.grid(row=0,column=2)

    colon_2 = Label(set_alarm_time_frame,text=":",font=("Arial",30,"bold"))
    colon_2.grid(row=0,column=3)

    alarm_second = Entry(set_alarm_time_frame,width=2,font=("Arial",30,"bold"))
    alarm_second.grid(row=0,column=4)

    alarm_ampm = Entry(set_alarm_time_frame,width=3,font=("Arial",30,"bold"))
    alarm_ampm.grid(row=0,column=5,padx=10)

    """made a new button frame to use two button cancel and create alarm to enterd time in entry"""
    button = Frame(new_window)
    button.pack(pady=15)

    cancel = Button(button,text="cancel",fg="white",bg="#14A3CF",font=("Arial",20,"bold"),command=lambda:new_window.destroy())
    cancel.grid(row=0,column=2)

    """set alarm based by enterd time"""
    create = Button(button,text="create",fg="white",bg="black",font=("Arial",20,"bold"),command=set_alarm)
    create.grid(row=0,column=5,padx=10)


"""i have made a add_alarm button to show a new_window that show in this window alarm time"""

add_alarm = Button(window,text="Add Alarm",fg="#ffffff",bg="#5C85D0",font=("Arial",30,"bold"),command=create_alarm)
add_alarm.pack()

window.mainloop()