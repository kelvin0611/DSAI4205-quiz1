import sys,asyncio,re
from playwright.sync_api import sync_playwright
kx=open('/opt/npm-tools/node_modules/katex/dist/katex.min.js').read()
ar=open('/opt/npm-tools/node_modules/katex/dist/contrib/auto-render.min.js').read()
css=open('/opt/npm-tools/node_modules/katex/dist/katex.min.css').read()
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':390,'height':800})
    def route(r):
        u=r.request.url
        if 'katex.min.js' in u: r.fulfill(body=kx,content_type='application/javascript')
        elif 'auto-render' in u: r.fulfill(body=ar,content_type='application/javascript')
        elif 'katex.min.css' in u: r.fulfill(body=css,content_type='text/css')
        elif u.startswith('file:'): r.continue_()
        else: r.abort()
    pg.route('**/*',route); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    for f in sys.argv[1:]:
        pg.goto('file://'+__import__('os').path.abspath('out/'+f)); pg.wait_for_timeout(800)
        pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)"); pg.wait_for_timeout(300)
        r=pg.evaluate("""()=>({sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth,
          kd:[...document.querySelectorAll('.katex-display')].filter(e=>e.scrollWidth>e.clientWidth+1).length,
          ke:document.querySelectorAll('.katex-error').length,
          shotsOpenDefault:0})""")
        print(f,r,'jserr',errs)
    b.close()
