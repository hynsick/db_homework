import flet
print('AppView members:')
for m in flet.AppView:
    print(' -', m, m.value)
print('\nAvailable AppView names:', [m.name for m in flet.AppView])
