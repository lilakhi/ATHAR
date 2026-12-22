import tkinter as tk
from tkinter import messagebox
import os,time,math
from pathlib import Path
from datetime import datetime
from engine import Game,level,window,schedule,NAMES
import native as win

root=tk.Tk()
root.withdraw()
root.title('ATHAR   /   Atyab')
root.iconbitmap(str(Path(__file__).with_name('athar.ico').resolve()))
root.resizable(False,False)
base=Path(os.environ['LOCALAPPDATA'])/'Atyab'/'ATHAR'
base.mkdir(parents=True,exist_ok=True)
game=Game(base/'progress.json')
d=game.d
bg='#0a121a'
panel='#12212d'
mint='#62efc9'
blue='#94baff'
white='#f0f7fa'
muted='#a2b7c8'
gold='#f6c884'
c=tk.Canvas(root,width=460,height=524,bg=bg,highlightthickness=0)
c.pack()
def label(x,y,t,size=13,col=white,bold=False,anchor='w',mono=False):
    c.create_text(x,y,text=t,anchor=anchor,fill=col,font=('Consolas' if mono else 'Segoe UI',-size,'bold' if bold else 'normal'))
def box(x,y,r,b,color):
    c.create_rectangle(x,y,r,b,fill=color,width=0)
def bar(x,y,w,f,color):
    box(x,y,x+w,y+5,'#283b49')
    if f: box(x,y,x+max(1,int(w*f)),y+5,color)
def draw():
    c.delete('all')
    c.create_line(24,39,34,18,44,39,fill=mint,width=4)
    box(32,34,36,38,mint)
    label(57,30,'A T H A R',18,white,True)
    label(435,30,'●  LOCAL    /    003',12,mint,True,'e',True)
    box(22,60,438,191,panel)
    for j in range(14):
        pts=[]
        for i in range(200):
            pts.extend([238+i,114+j*3-47*math.exp(-((i-118-j*3)/39)**2)-16*math.sin(i/27+j*.13)])
        c.create_line(*pts,fill=['#235562','#277578','#349488','#52d9bb'][j//4])
    n,p,g=level(game.xp)
    label(40,83,'OVERALL LEVEL',12,muted,True,mono=True)
    label(38,119,f'{n:02}',42,white,True)
    label(420,151,f'{game.xp:,} XP',14,mint,True,'e',True)
    label(40,151,f'{g-p:,} XP to level {n+1}',13,muted)
    bar(40,169,380,p/g,mint)
    label(23,217,'SKILLS',13,white,True,mono=True)
    label(436,217,'1 INPUT = 1 XP',12,muted,False,'e',True)
    for i,(title,source,x,color) in enumerate([('Scripting','Key presses',d['keys'],mint),('Precision','Mouse clicks',d['clicks'],blue)]):
        a=22+i*214
        box(a,238,a+202,348,panel)
        l,v,m=level(x)
        label(a+14,260,title,17,white,True)
        label(a+187,260,f'LV {l:02}',13,color,True,'e',True)
        label(a+14,291,source,13,muted)
        label(a+187,291,f'{x:,}',14,white,True,'e',True)
        bar(a+14,316,174,v/m,color)
        label(a+14,334,f'{v:,} / {m:,} XP',11,muted,mono=True)
    box(22,366,438,450,panel)
    if d['enabled']:
        key,start,end,nxt=window(datetime.now(),d['times'])
        title=key.split()[1]+'  /  Break bonus'
        info='Next reminder  ·  '+nxt+'  '+end.strftime('%H:%M')
        status='Earned  +25 XP' if key in d['claims'] else ('%02d:%02d / 15:00'%divmod(int(game.elapsed),60) if game.armed else 'Awaiting input')
    else:
        title='Prayer reminders'
        info='Set five local times to enable the 15-minute break bonus.'
        status='OFF'
    label(38,391,title,16,white,True)
    label(422,391,status,13,gold,True,'e',True)
    label(38,424,info,13,muted)
def button(parent,t,func,color=panel):
    return tk.Button(parent,text=t,command=func,fg=bg if color==mint else white,bg=color,activebackground=blue,activeforeground=bg,font=('Segoe UI',-13,'bold'),bd=0,cursor='hand2',relief='flat')
def settings():
    dialog=tk.Toplevel(root)
    dialog.title('ATHAR  /  Prayer reminders')
    dialog.configure(bg=bg)
    dialog.resizable(False,False)
    dialog.transient(root)
    def line(t):
        tk.Label(dialog,text=t,justify='left',fg=white,bg=bg,font=('Segoe UI',-14)).pack(anchor='w',padx=21,pady=10)
    enabled=tk.BooleanVar(value=d['enabled'])
    tk.Checkbutton(dialog,text='Enable reminders and break bonus',variable=enabled,fg=mint,bg=bg,selectcolor=panel,activebackground=bg,activeforeground=mint,font=('Segoe UI',-15,'bold')).pack(pady=15)
    line('Enter your masjid times in 24-hour format.\nThese repeat daily on the Windows clock.\nAdjust them as the timetable changes.')
    fields=[]
    for name,val in zip(NAMES,d['times'] or ['']*5):
        row=tk.Frame(dialog,bg=panel)
        row.pack(fill='x',padx=20,pady=2)
        tk.Label(row,text=name,bg=panel,fg=white,font=('Segoe UI',-14)).pack(side='left',padx=12)
        e=tk.Entry(row,width=7,font=('Consolas',-17),justify='center')
        e.insert(0,val)
        e.pack(side='right',padx=10,pady=5)
        fields.append(e)
    line('15 minutes without input earns 25 XP once\nper window. Mouse movement resets the timer.')
    def apply():
        try: values=schedule([e.get() for e in fields])
        except ValueError:
            if enabled.get():
                messagebox.showerror('Check times','Use HH:MM in increasing order from Fajr to Isha.',parent=dialog)
                return
            values=d['times']
        d.update(enabled=enabled.get(),times=values)
        game.reset()
        game.save()
        dialog.destroy()
        draw()
    button(dialog,'Save settings',apply,mint).pack(fill='x',padx=20,pady=15,ipady=8)
    dialog.grab_set()
def show():
    draw()
    root.deiconify()
    root.lift()
    root.focus_force()
def quit_app():
    win.stop()
    k,m=win.collect()
    d['keys']+=k
    d['clicks']+=m
    game.save()
    root.destroy()
def hide():
    game.save()
    root.withdraw()
for x,w,t,f,col in [(22,148,'Prayer settings',settings,panel),(180,95,'Exit',quit_app,panel),(285,153,'Hide to tray',hide,mint)]:
    button(root,t,f,col).place(x=x,y=468,width=w,height=36)
root.protocol('WM_DELETE_WINDOW',hide)
root.bind('<Escape>',lambda e: hide() if e.widget==root else None)
last_save=time.monotonic()
previous=None
dirty=False
def tick():
    global previous,last_save,dirty
    while not win.events.empty():
        ev=win.events.get()
        if ev=='open': show()
        else:
            messagebox.showerror('ATHAR',ev)
            quit_app()
            return
    now=datetime.now()
    clock=time.monotonic()
    k,m=win.collect()
    dirty=dirty or bool(k+m)
    game.tick(now,clock,win.idle(),k,m)
    if d['enabled']:
        key,start,_,_=window(now,d['times'])
        if previous!=key and (now-start).total_seconds()<60:
            win.remind(key.split()[1])
        previous=key
    if dirty and clock-last_save>=10:
        game.save()
        last_save=clock
        dirty=False
    if root.state()=='normal': draw()
    root.after(500,tick)
if not game.path.exists():
    if not messagebox.askokcancel('Welcome to ATHAR','While running, ATHAR counts keyboard presses and mouse clicks across Windows, including in private apps. Only totals, settings and earned break IDs are saved locally. No typed text or key identities are saved.\n\nRight-click the teal A for skills. Exit stops counting.\n\nStart counting?'):
        raise SystemExit
    game.save()
    show()
win.thread.start()
tick()
root.mainloop()
