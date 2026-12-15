"""Render the four-second teaching shot. Install the example's JS dependency first."""
from pathlib import Path
import os, argparse, subprocess as sp, socket, time, base64
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
LAB = ROOT/'examples/handoff'
def render(out, width):
    if out.suffix.lower()!='.mp4' or out.exists() or ROOT in out.parents:
        raise ValueError('Choose a new MP4 path outside the skill')
    out.parent.mkdir(parents=True,exist_ok=True)
    with socket.socket() as s:
        s.bind(('127.0.0.1',0))
        port=s.getsockname()[1]
    server=sp.Popen(['node','preview.mjs'],cwd=LAB,env=dict(os.environ,PORT=str(port)))
    writer=None
    try:
        for _ in range(160):
            if server.poll() is not None:
                raise RuntimeError('Start failed. Install three in the lesson folder or set THREE_ROOT.')
            with socket.socket() as s:
                s.settimeout(.1)
                if s.connect_ex(('127.0.0.1',port))==0:
                    break
            time.sleep(.05)
        else:
            raise RuntimeError('Local preview server timed out')
        with sync_playwright() as pw:
            browser=pw.chromium.launch(channel=os.getenv('ASTRA_BROWSER','chrome') or None,
                                 headless=True,args=['--enable-gpu','--ignore-gpu-blocklist'])
            page=browser.new_page(viewport=dict(width=width,height=width*9//16))
            errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.on('console',lambda m:errors.append(m.text) if m.type=='error' and '404' not in m.text else None)
            page.goto(f'http://127.0.0.1:{port}/?frame=0&clean=1&w={width}')
            page.wait_for_function("typeof window.renderFrame==='function'")
            dims=page.evaluate('()=>{const c=document.querySelector("#shot");return [c.width,c.height]}')
            if dims!=[width,width*9//16]:
                raise RuntimeError(f'Canvas size is {dims}')
            writer=sp.Popen([os.getenv('FFMPEG','ffmpeg'),'-v','error','-n','-f','image2pipe',
                  '-vcodec','mjpeg','-framerate','60','-i','-','-i',str(LAB/'lesson.wav'),
                  '-vf','scale=in_range=full:in_color_matrix=bt601:out_range=tv:out_color_matrix=bt709,format=yuv420p',
                  '-c:v','libx264','-crf','14','-preset','fast','-threads','6','-colorspace','bt709',
                  '-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k','-movflags','+faststart',str(out)],
                  stdin=sp.PIPE)
            for frame in range(240):
                jpg=page.evaluate("""f=>{window.renderFrame(f);
                   return document.querySelector('#shot').toDataURL('image/jpeg',.995).split(',')[1]}""",frame)
                if errors:
                    raise RuntimeError(errors[0])
                writer.stdin.write(base64.b64decode(jpg))
            writer.stdin.close()
            if writer.wait()!=0:
                raise RuntimeError('Encoder error')
            browser.close()
        print('Rendered',out,flush=True)
    finally:
        if writer and writer.poll() is None:
            writer.terminate()
            writer.wait()
        if server.poll() is None:
            server.terminate()
            server.wait()
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('out',type=Path)
    p.add_argument('--width',type=int,choices=(960,1280,1920),default=1920)
    args=p.parse_args()
    render(args.out.resolve(),args.width)
