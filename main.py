from math import floor
from tkinter import *
# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20

reps = 1
checkmarks = ''
timer = None

# ---------------------------- TIMER RESET ------------------------------- # 
def reset_timer():
    global checkmarks
    global reps
    reps = 0
    window.after_cancel(timer)
    title_label.config(text='TIMER', fg=GREEN)
    checkmarks = ''
    checkmark_label.config(text=checkmarks)
    canvas.itemconfig(timer_text, text='00:00')


# ---------------------------- TIMER MECHANISM ------------------------------- #
def start_timer():
    global reps
    countdown_time = 0
    if reps % 2 == 0 and reps % 8 != 0 and reps != 0:
        countdown_time = SHORT_BREAK_MIN * 60
        title_label.config(text='BREAK', fg=PINK)
    elif reps % 8 == 0 and reps != 0:
        countdown_time = LONG_BREAK_MIN * 60
        title_label.config(text='BREAK', fg=RED)
    else:
        countdown_time = WORK_MIN * 60
        title_label.config(text='WORK', fg=GREEN)

    countdown(countdown_time)
    reps += 1

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #
def countdown(count):
    global timer
    global checkmarks
    minutes = floor(count / 60)
    seconds = count % 60

    if seconds < 10:
        seconds = f'0{seconds}'

    canvas.itemconfig(timer_text, text=f'{minutes}:{seconds}')
    if count > 0:
        timer = window.after(1000, countdown, count - 1)
    else:
        start_timer()
        if reps % 2 != 0:
            checkmarks += '✔'
            checkmark_label.config(text=checkmarks)

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title('Pomodoro')
window.config(padx=100, pady=50, bg=YELLOW)


canvas = Canvas(width=200, height=224,bg=YELLOW, highlightthickness=0)
tomato_img = PhotoImage(file='tomato.png')
canvas.create_image(100, 112, image=tomato_img)
timer_text = canvas.create_text(100,130, text='00:00', fill='white', font=(FONT_NAME, 35, 'bold'))
canvas.grid(row=1,column=1)

title_label = Label(text='TIMER', fg=GREEN, bg=YELLOW, font=(FONT_NAME, 40, 'bold'))
title_label.grid(row=0,column=1)

start_button = Button(text='Start', bg='white', font=(FONT_NAME, 12), highlightthickness=0, command=start_timer)
start_button.grid(row=2,column=0)

reset_button = Button(text='Reset', bg='white', font=(FONT_NAME, 12), highlightthickness=0, command=reset_timer)
reset_button.grid(row=2, column=2)

checkmark_label = Label(bg=YELLOW, fg=GREEN, font=(FONT_NAME, 12))
checkmark_label.grid(row=3,column=1)


window.mainloop()