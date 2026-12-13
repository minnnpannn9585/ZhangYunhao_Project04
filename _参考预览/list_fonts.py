import winreg
key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows NT\CurrentVersion\Fonts")
want = ("kai", "xing", "script", "hand", "print", "ink", "comic", "楷", "行", "隶", "幼", "舒", "草", "pencil", "marker", "caveat", "seg")
i = 0
while True:
    try:
        name, value, _ = winreg.EnumValue(key, i)
    except OSError:
        break
    i += 1
    low = name.lower()
    if any(w in low or w in name for w in want):
        print(name, "=>", value)
