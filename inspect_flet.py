import flet
import inspect

attrs = [a for a in dir(flet) if any(k in a.upper() for k in ('WEB','BROWSER','VIEW','APP'))]
print('Flet attrs matching WEB/BROWSER/VIEW/APP:')
for a in attrs:
    print(' -', a)

try:
    print('\napp signature:', inspect.signature(flet.app))
except Exception as e:
    print('Could not get app signature:', e)

# show module version
print('\nFlet version:', getattr(flet, '__version__', 'unknown'))
