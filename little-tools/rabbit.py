import ahk
from datetime import datetime

a = ahk.AHK(version='v2')


def opti_paste():
    i = a.input_box(title='Password', prompt='Password', hide=True)
    if i:
        a.send_raw(i)


def date_paste_iso():
    time = datetime.now().astimezone().replace(microsecond=0).isoformat()
    a.send_raw(f'`{time}`')


def date_paste_rabbit():
    time = datetime.now()
    a.send_raw(f'`{time.date()} {time.hour:02}:{time.minute:02}`')


if __name__ == '__main__':
    a.add_hotkey('!i', opti_paste)
    a.add_hotkey('!0', date_paste_iso)
    a.add_hotkey('!9', date_paste_rabbit)


a.start_hotkeys()
a.block_forever()
