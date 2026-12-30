"""Renders the pictures in print/gallery with Fusion's local renderer.

Runs inside Fusion with Tracker_Halter_2 open, read-only and unchanged. It moves parts for the
exploded view: close the design without saving afterwards."""
import os, math, time
import adsk.core, adsk.fusion

REPO = '~/Coding/bicycle_tracker_mount'  # where this repository is checked out
SIZE, QUALITY = (1600, 1200), 75
SCREW = 'Innensechskantschraube'
# az/el: camera direction in degrees, width: visible width in cm, explode: offset along Z in cm
SHOTS = [
    {'name': 'hero', 'az': -35, 'el': 32, 'width': 11.5},
    {'name': 'exploded', 'az': -40, 'el': 18, 'width': 15, 'ground': False,
     'explode': {'part_A': -1.8, '_Bluetooth tracker': 1.4, 'part_B': 3.2, SCREW: 5.0}},
    {'name': 'open', 'az': -25, 'el': 48, 'width': 11, 'hide': ['part_B', SCREW]},
    {'name': 'mounted', 'az': 20, 'el': 68, 'width': 11, 'ground': False},
]


def run(_context: str):
    app = adsk.core.Application.get()
    d = app.activeDocument
    assert d.name.startswith('Tracker_Halter_2') and d.dataFile.isReadOnly and not d.isModified
    des = adsk.fusion.Design.cast(d.products.itemByProductType('DesignProductType'))
    out = os.path.join(os.path.expanduser(REPO), 'print', 'gallery')
    s = des.renderManager.sceneSettings
    s.backgroundSolidColor = adsk.core.Color.create(222, 227, 234, 255)
    s.isGroundReflections = False
    r = des.renderManager.rendering
    r.aspectRatio = adsk.fusion.RenderAspectRatios.CustomRenderAspectRatio
    r.resolutionWidth, r.resolutionHeight = SIZE
    r.renderQuality = QUALITY
    r.isBackgroundTransparent = False
    vp = app.activeViewport
    occs = list(des.rootComponent.allOccurrences)
    visible = {o.fullPathName: o.isLightBulbOn for o in occs}
    home = {o.fullPathName: o.transform2 for o in occs}

    def find(prefix):
        return [o for o in occs if o.component.name.startswith(prefix)]

    for shot in SHOTS:
        for o in occs:
            o.isLightBulbOn = visible[o.fullPathName]
        for prefix, dz in shot.get('explode', {}).items():
            for o in find(prefix):
                m = o.transform2
                t = m.translation
                m.translation = adsk.core.Vector3D.create(t.x, t.y, t.z + dz)
                o.transform2 = m
        for prefix in shot.get('hide', []):
            for o in find(prefix):
                o.isLightBulbOn = False
        adsk.doEvents()
        s.isGroundDisplayed = shot.get('ground', True)
        boxes = [b.boundingBox for o in occs if o.isVisible for b in o.bRepBodies if b.isVisible]
        t = adsk.core.Point3D.create(*[(min(getattr(x.minPoint, k) for x in boxes)
                                        + max(getattr(x.maxPoint, k) for x in boxes)) / 2 for k in 'xyz'])
        a, e = math.radians(shot['az']), math.radians(shot['el'])
        direction = adsk.core.Vector3D.create(math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e))
        angle = 0.3
        direction.scaleBy(shot['width'] * min(vp.width, vp.height) / vp.width / 2 / math.tan(angle / 2))
        eye = t.copy()
        eye.translateBy(direction)
        c = adsk.core.Camera.create()
        c.cameraType = adsk.core.CameraTypes.PerspectiveCameraType
        c.target, c.eye = t, eye
        c.upVector = adsk.core.Vector3D.create(0, 0, 1)
        c.perspectiveAngle = angle
        fu = r.startLocalRender(os.path.join(out, shot['name'] + '.jpg'), c)
        while fu.renderState in (adsk.fusion.LocalRenderStates.QueuedLocalRenderState,
                                 adsk.fusion.LocalRenderStates.ProcessingLocalRenderState):
            adsk.doEvents()
            time.sleep(0.2)
        print(shot['name'], fu.renderState, flush=True)
        if 'explode' in shot:
            for name in [o.fullPathName for p in shot['explode'] for o in find(p)]:
                next(o for o in occs if o.fullPathName == name).transform2 = home[name]
