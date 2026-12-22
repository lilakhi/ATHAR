import ctypes,runpy,traceback
try:
    runpy.run_module('athar',run_name='__main__')
except Exception:
    ctypes.windll.user32.MessageBoxW(None,traceback.format_exc(),'ATHAR startup error',16)
