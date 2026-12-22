"""Windows 10/11 x64. Only aggregate button and keyboard make counts leave the input handler."""
import ctypes as c
from ctypes import wintypes as w
import threading,queue
from pathlib import Path
U=c.WinDLL('user32',use_last_error=True)
S=c.WinDLL('shell32',use_last_error=True)
K=c.WinDLL('kernel32',use_last_error=True)
P=c.c_void_p
D=w.DWORD
H=w.WORD
I=c.c_ssize_t
A=c.c_size_t
def api(lib,name,out,*args):
    f=getattr(lib,name)
    f.argtypes=args
    f.restype=out
    return f
def check(v):
    if not v: raise c.WinError(c.get_last_error())
    return v
mutex=check(api(K,'CreateMutexW',P,P,w.BOOL,w.LPCWSTR)(None,False,'Local\\Atyab.Athar.01'))
if c.get_last_error()==183:
    U.MessageBoxW(None,'ATHAR is running. Right-click the teal A near your clock.','ATHAR',0)
    raise SystemExit
if c.sizeof(P)!=8: raise RuntimeError('Use 64-bit Python')
class Device(c.Structure):
    _fields_=[('page',H),('usage',H),('flags',D),('target',P)]
class Icon(c.Structure):
    _fields_=[('size',D),('hwnd',P),('id',D),('flags',D),('message',D),('icon',P),('tip',c.c_wchar*128),('state',D),('mask',D),('info',c.c_wchar*256),('timeout',D),('title',c.c_wchar*64),('style',D),('guid',c.c_byte*16),('balloon',P)]
class Idle(c.Structure):
    _fields_=[('size',D),('tick',D)]
def idle():
    x=Idle(8,0)
    return ((K.GetTickCount()-x.tick)&0xffffffff)/1000 if U.GetLastInputInfo(c.byref(x)) else 0
proc=c.WINFUNCTYPE(I,P,D,A,I)
subclass=api(U,'SetWindowLongPtrW',I,P,c.c_int,P)
forward=api(U,'CallWindowProcW',I,I,P,D,A,I)
raw=api(U,'GetRawInputData',D,I,D,P,P,D)
notify=api(S,'Shell_NotifyIconW',w.BOOL,D,P)
post=api(U,'PostMessageW',w.BOOL,P,D,A,I)
events=queue.SimpleQueue()
lock=threading.Lock()
counts=[0,0]
def collect():
    with lock:
        result=tuple(counts)
        counts[:]=[0,0]
        return result
def pump():
    try:
        global hwnd,icon
        hwnd=check(api(U,'CreateWindowExW',P,D,w.LPCWSTR,w.LPCWSTR,D,c.c_int,c.c_int,c.c_int,c.c_int,P,P,P,P)(0,'STATIC','Athar events',0,0,0,0,0,None,None,None,None))
        handle=check(api(U,'LoadImageW',P,P,w.LPCWSTR,D,c.c_int,c.c_int,D)(None,str(Path(__file__).with_name('athar.ico').resolve()),1,32,32,16))
        icon=Icon(c.sizeof(Icon),hwnd,1,7,0x8001,handle,'ATHAR  |  Right-click for skills')
        restart=U.RegisterWindowMessageW('TaskbarCreated')
        @proc
        def handler(h,msg,a,b):
            if msg==255:
                buf=(c.c_ubyte*64)()
                size=D(64)
                n=raw(b,0x10000003,buf,c.byref(size),24)
                if 40<=n<=64:
                    kind=buf[0]
                    if kind==1 and not (buf[26]&1):
                        with lock: counts[0]+=1
                    elif kind==0 and (buf[28]&0x55 or buf[29]&1):
                        with lock: counts[1]+=1
                c.memset(buf,0,64)
            elif msg==0x8001 and b in (0x205,0x202,0x405):
                events.put('open')
            elif msg==restart and restart:
                notify(0,c.byref(icon))
            elif msg==0x8002:
                U.PostQuitMessage(0)
                return 0
            return forward(old,h,msg,a,b)
        old=check(subclass(hwnd,-4,c.cast(handler,P)))
        devices=(Device*2)(Device(1,6,256,hwnd),Device(1,2,256,hwnd))
        check(U.RegisterRawInputDevices(devices,2,c.sizeof(Device)))
        check(notify(0,c.byref(icon)))
        msg=w.MSG()
        while U.GetMessageW(c.byref(msg),None,0,0)>0:
            U.DispatchMessageW(c.byref(msg))
        notify(2,c.byref(icon))
        subclass(hwnd,-4,old)
        api(U,'DestroyWindow',w.BOOL,P)(hwnd)
    except Exception as e: events.put(str(e))
def remind(name):
    note=Icon(c.sizeof(Icon),hwnd,1,16)
    note.title='ATHAR   /   '+name
    note.info='Your scheduled time is here. A 15-minute break earns 25 XP.'
    note.style=16
    notify(1,c.byref(note))
thread=threading.Thread(target=pump,daemon=True)
def stop():
    if 'hwnd' in globals() and hwnd:
        post(hwnd,0x8002,0,0)
        thread.join(1)
