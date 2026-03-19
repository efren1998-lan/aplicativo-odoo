import zipfile, os, sys
apk=r'C:\Users\efren\Desktop\APLICATIVO ODOO\odoo_boiler_app\build\app\outputs\flutter-apk\app-debug.apk'
if not os.path.exists(apk):
    print('apk not found')
    sys.exit(1)
with zipfile.ZipFile(apk) as z:
    names=z.namelist()
    print('archive contains', len(names), 'entries')
    found=False
    for n in names:
        data=z.read(n)
        if b'Conectar con Odoo' in data or b'Login Odoo' in data:
            print('Found string inside', n)
            found=True
    if not found:
        print('not found anywhere')
