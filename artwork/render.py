#!/usr/bin/env python3
"""Approved Flow icon and dusty-rose tile; deterministic vector rasterization."""
from pathlib import Path
from io import BytesIO
import cairosvg
from PIL import Image, ImageDraw, ImageFont
root=Path(__file__).resolve().parent
S=4
def flow(size):
    b=cairosvg.svg2png(url=str(root/"flow.svg"),output_width=size*S,output_height=size*S)
    return Image.open(BytesIO(b)).convert("RGBA")
icon=Image.new("RGBA",(256*S,256*S))
icon.alpha_composite(flow(232),(12*S,12*S))
icon.resize((256,256),Image.Resampling.LANCZOS).save(root/"icon.png")
tile=Image.new("RGBA",(600*S,200*S),"#593B50")
tile.alpha_composite(flow(140),(30*S,30*S))
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",87*S)
layer=Image.new("RGBA",tile.size)
d=ImageDraw.Draw(layer)
d.text((209*S,100*S),"Canvas",font=font,anchor="lm",fill="#FFF0F8")
b=layer.getbbox()
block=layer.crop(b)
tile.alpha_composite(block,(b[0],(tile.height-block.height)//2))
tile.resize((600,200),Image.Resampling.LANCZOS).convert("RGB").save(root/"tile.png")
