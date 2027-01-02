import bpy,math
def kamera(s,x,y,z,tx,ty,F=2400,hz=1010):
    """Kamera tegak: garis vertikal tetap lurus. (tx,ty) = titik di lantai yang dituju, F = tele (2400 biasa, 3400 dekat), hz = tinggi cakrawala di layar 1920 (titik setinggi z kamera)."""
    c=bpy.data.objects.get('kam')
    if not c:c=bpy.data.objects.new('kam',bpy.data.cameras.new('kam'));s.collection.objects.link(c)
    d=c.data;d.sensor_fit='VERTICAL';d.sensor_height=24;d.lens=F/1920*24;d.shift_y=(hz-960)/1920;d.clip_end=1000;c.location=(x,y,z);c.rotation_euler=(math.pi/2,0,-math.atan2(tx-x,ty-y));s.camera=c;s.render.resolution_x=1080;s.render.resolution_y=1920;return c
