Y="#FFD200"; W="#FFFFFF"; BG="#0B0F1A"
s=78; top=350; H=300; bot=top+H
x0=99
def T(x): return f'<rect x="{x}" y="{top}" width="250" height="{s}" fill="{W}"/><rect x="{x+86}" y="{top}" width="{s}" height="{H}" fill="{W}"/>'
def E(x):
    mid=top+(H-s)/2
    h=s*0.78; my=top+(H-h)/2
    bx=x+s+18; ex=x+248
    arrow=f'<polygon points="{bx},{my} {ex-h*0.55},{my} {ex},{my+h/2} {ex-h*0.55},{my+h} {bx},{my+h}" fill="{Y}"/>'
    return (f'<rect x="{x}" y="{top}" width="{s}" height="{H}" fill="{W}"/>'
            f'<rect x="{x}" y="{top}" width="200" height="{s}" fill="{W}"/>'
            f'<rect x="{x}" y="{bot-s}" width="200" height="{s}" fill="{W}"/>'+arrow)
def X(x):
    w=260; d=96
    a=f'<polygon points="{x},{top} {x+d},{top} {x+w},{bot} {x+w-d},{bot}" fill="{W}"/>'
    b=f'<polygon points="{x+w-d},{top} {x+w},{top} {x+d},{bot} {x},{bot}" fill="{W}"/>'
    return a+b
xe=x0+250+46; xx=xe+212+52
letters=T(x0)+E(xe)+X(xx)
def svg(body,bgc=True):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width="2048" height="2048">{body}</svg>'
circle=(f'<circle cx="500" cy="500" r="490" fill="{BG}"/>'
        f'<circle cx="500" cy="500" r="462" fill="none" stroke="{Y}" stroke-width="14"/>'
        f'<g transform="translate(500 500) scale(0.82) translate(-{(x0+xx+260)/2} -500)">{letters}</g>')
open("tex_profile.svg","w").write(svg(circle))
word=f'<g transform="translate(500 500) scale(1.12) translate(-{(x0+xx+260)/2} -500)">{letters}</g>'
open("tex_wordmark.svg","w").write(svg(word))
# preview of wordmark on dark photo-like bg
open("tex_wordmark_preview.svg","w").write(svg(f'<rect width="1000" height="1000" fill="#2a3140"/>'+word))
