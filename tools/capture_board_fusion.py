"""Fusion script: capture the Rev 2.1 3D PCB for the manual figures.

Run in Fusion with the 3D PCB of the shield ("DMC-Lite-Rev...-10P") open. First update the 3D PCB from the
board. The script changes only the view and does not save the document. Then run prepare_board_images.py on the output folder.
"""
import os
import time
import adsk.core

OUT = os.environ.get('BOARD_CAPTURE_DIR', os.path.expanduser('~/Desktop/board-capture'))
# name, target, eye, up, width and height in cm, pixels. The top view fits FULL in build_guide_figures.py.
SHOTS = [
    ('top', (.2397, -4.276, 0), (.2397, -4.276, 50), (0, 1, 0), 8.137, 10.172, 5120, 6400),
    ('iso', (.24, -4.1, .3), (30.24, 9.9, 38), (0, 0, 1), 12.6, 9.6, 2520, 1920),
    ('j5', (3, -1.7, .4), (33, 6.3, 28), (0, 0, 1), 5.6, 4.4, 2240, 1760),
]


def run(_):
    app = adsk.core.Application.get()
    previous = app.activeDocument
    doc = next(d for d in app.documents
               if d.name.startswith('DMC-Lite-Rev') and '-10P' in d.name and d.objectType == 'adsk::fusion::FusionDocument')
    os.makedirs(OUT, exist_ok=True)
    doc.activate()
    view = app.activeViewport
    camera, style = view.camera, view.visualStyle
    try:
        for name, target, eye, up, w, h, pw, ph in SHOTS:
            c = view.camera
            c.isSmoothTransition = False
            c.cameraType = adsk.core.CameraTypes.OrthographicCameraType
            c.target = adsk.core.Point3D.create(*target)
            c.eye = adsk.core.Point3D.create(*eye)
            c.upVector = adsk.core.Vector3D.create(*up)
            c.setExtents(w, h)
            view.camera = c
            view.visualStyle = adsk.core.VisualStyles.ShadedWithVisibleEdgesOnlyVisualStyle
            view.refresh()
            adsk.doEvents()
            time.sleep(.3)
            adsk.doEvents()
            o = adsk.core.SaveImageFileOptions.create(os.path.join(OUT, name + '.png'))
            o.width, o.height, o.isAntiAliased, o.isBackgroundTransparent = pw, ph, True, True
            print(name, view.saveAsImageFileWithOptions(o))
    finally:
        camera.isSmoothTransition = False
        view.visualStyle = style
        view.camera = camera
        previous.activate()
