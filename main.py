from ursina import *

app = Ursina()

pixelmap = Entity(model='pixelworld1.obj', scale=1, bool=True)

EditorCamera()


def update():
    if held_keys['1']:
        pixelmap.model = 'pixelworld1.obj'
    if held_keys['2']:
        pixelmap.model = 'pixelworld2.obj'
    if held_keys['3']:
        pixelmap.model = 'pixelworld3.obj'
    if held_keys['4']:
        pixelmap.model = 'pixelworld4.obj'
    if held_keys['5']:
        pixelmap.model = 'pixelworld5.obj'
    if held_keys['6']:
        pixelmap.model = 'pixelworld6.obj'
    if held_keys['7']:
        pixelmap.model = 'pixelworld7.obj'

app.run()