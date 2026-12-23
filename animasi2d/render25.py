import sys,subprocess,os
from shot25 import page,jpg
from playwright.sync_api import sync_playwright
i,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
with sync_playwright() as p:
    br,g=page(p);o=f'h{i}.tmp.mp4'
    q=subprocess.Popen(f'ffmpeg -y -v error -f image2pipe -framerate 60 -c:v mjpeg -i - -c:v libx264 -crf 20 -preset veryfast -pix_fmt yuv420p -vf eq=contrast=1.07:saturation=1.16:gamma=1.04,scale=out_color_matrix=bt709:out_range=tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -video_track_timescale 15360 {o}'.split(),stdin=subprocess.PIPE)
    for n in range(a,b):q.stdin.write(jpg(g,n/60))
    q.stdin.close()
    if q.wait()==0:os.rename(o,f'h{i}.mp4')
    br.close()
