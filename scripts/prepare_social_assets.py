from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import sys
root=Path(__file__).resolve().parents[1]
source=Path(sys.argv[1]);out=root/'docs/assets'
out.mkdir(parents=True,exist_ok=True)
for name in ('orchestrator','adk','ai-validator','data-validator','integration','sync'):
    with Image.open(source/(name+'.png')) as im:
        im.convert('RGB').resize((1280,640),Image.Resampling.LANCZOS).save(out/(name+'.png'),optimize=True)
with Image.open(out/'nokto-logo.png') as im:
    logo=im.convert('RGBA')
fonts=Path('C:/Windows/Fonts')
def font(name,size):return ImageFont.truetype(str(fonts/name),size)
def card(file,kicker,title,lines,tags):
    im=Image.new('RGB',(1280,640),'#0b0f0a')
    for y in range(640):
        for x in range(1280):
            t=max(0,1-(((x-700)/960)**2+((y-0)/580)**2)**.5)
            im.putpixel((x,y),(11+int(20*t),15+int(23*t),10+int(9*t)))
    d=ImageDraw.Draw(im)
    d.rectangle((0,0,1279,6),fill='#b8e05a');d.rectangle((0,633,1279,639),fill='#95bf47')
    im.paste(logo,(56,29),logo)
    d=ImageDraw.Draw(im);d.line((56,92,1224,92),fill='#42512d')
    d.text((56,148),kicker,font=font('segoeuib.ttf',20),fill='#b8e05a')
    d.text((56,199),title,font=font('segoeuib.ttf',67),fill='#f1f6ee')
    d.rectangle((56,292,152,296),fill='#b8e05a')
    for i,line in enumerate(lines):
        d.text((56,337+i*39),line,font=font('segoeui.ttf',30),fill='#c1cdba')
    d.text((56,501),tags,font=font('segoeuib.ttf',21),fill='#b8e05a')
    d.line((56,574,1224,574),fill='#42512d')
    d.text((56,592),'NOKTO / OPEN ENGINEERING',font=font('segoeui.ttf',16),fill='#a7b5a9')
    im.save(out/(file+'.png'),optimize=True)
card('portal','ÅPEN KILDEKODE / 8 PROSJEKTER','OPEN ENGINEERING',['Bygg systemet. Verifiser resultatet.','AI · utvikling · datakvalitet · integrasjoner · handel'],'OFFENTLIG KODE / MIT')
card('spoke','SYKKEL / SERVICE / ABONNEMENT','SPOKE',['Sykkelservice og vedlikehold.','Forhandlingsbar abonnementspris.'],'REACT NATIVE / EXPO / PROTOTYPE')
card('haggle-brand','WEBMCP / SHOPIFY / HANDEL','HAGGLE',['Kundens AI forhandler med butikkens AI.','Prisgrenser håndheves i kode.'],'WEBMCP / JAVASCRIPT / SHOPIFY')
