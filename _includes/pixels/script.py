import numpy as np
from PIL import Image, ImageCms

"""
Ad hoc script to convert a pixelated picture into HTML. The input picture is
24 x 36 pixels and has a reduced palette (done using GIMP).

Here, we quantize the colors to their nearest 12-bit colors in L*a*b* space,
and then represent pixels by the fore- and background of lower half blocks.
We perform some optimizations to reduce the number of HTML elements, although
the end result is still somewhat heavy.
"""

# Initialize color mapping
srgb_p = ImageCms.createProfile("sRGB")
lab_p  = ImageCms.createProfile("LAB")
rgb2lab = ImageCms.buildTransformFromOpenProfiles(srgb_p, lab_p, "RGB", "LAB")
vals = np.arange(16) * 17
rgb = np.array(np.meshgrid(vals, vals, vals), dtype=np.uint8).T.reshape(-1, 64, 3)
rgb_im = Image.fromarray(rgb)
lab_im = ImageCms.applyTransform(rgb_im, rgb2lab)
## Resulting colors
lab = np.asarray(lab_im, dtype=float).reshape(-1, 3)
rgb = rgb.reshape(-1, 3)

# Process image
image = Image.open("in.png").convert()
arr = np.asarray(image)

im_lab = ImageCms.applyTransform(image, rgb2lab)
arr_lab = np.asarray(im_lab)

out_rgb = np.zeros_like(arr_lab)
out_lab = np.zeros_like(arr_lab)
h, w, _ = arr.shape
for i in range(h):
    for j in range(w):
        # Find closest quantized LAB color in Euclidean space
        idx = np.argmin(np.linalg.norm(lab - arr_lab[i, j], axis=-1))
        out_rgb[i, j] = rgb[idx]
        out_lab[i, j] = lab[idx]

def rgb_to_hex(vec):
    return '#%01x%01x%01x' % tuple(vec // 17)

fg_colors = set()
bg_colors = set()
for i in range(h // 2):
    for j in range(w):
        top_color = rgb_to_hex(out_rgb[2 * i, j])
        bot_color = rgb_to_hex(out_rgb[2 * i + 1, j])
        bg_colors.add(top_color)
        if bot_color != top_color:
            fg_colors.add(bot_color)
colors = sorted(fg_colors | bg_colors)
id_string = "0123456789abcdefghijklmnopqrstuvwxyz"
color_id = {c: id_string[i] for i, c in enumerate(colors)}
fg_colors = sorted(fg_colors)
bg_colors = sorted(bg_colors)

# Generate CSS
css = ""
css += """<style>
#pixels {
  white-space: pre;
  text-decoration: none;
  i {
    font-style: normal;
    display: inline-block;
  }
}
"""
for color in fg_colors:
    css += f".F{color_id[color]}{{color:{color}}}\n"
for color in bg_colors:
    css += f".B{color_id[color]}{{background-color:{color}}}\n"
css += "</style>"

# Generate HTML
html = ""
el = "i"
html += '<a id="pixels" href="https://mmm.isaac.ren/s/photo.jpg" title="Full photo (174 KB)"><span aria-hidden="true">'
for i in range(h // 2):
    j = 0
    curr_fg = ""
    curr_bg = ""
    curr_content = ""
    while j < w:
        top_color = rgb_to_hex(out_rgb[2 * i, j])
        bot_color = rgb_to_hex(out_rgb[2 * i + 1, j])
        bg = top_color
        fg = None if top_color == bot_color else bot_color
        
        if bg == curr_bg and (fg is None or fg == curr_fg):
            pass
        elif j != 0:  # output current content
            if curr_fg == "":
                html += f'<{el} class="B{color_id[curr_bg]}">{curr_content}</{el}>'
            else:
                html += f'<{el} class="B{color_id[curr_bg]} F{color_id[curr_fg]}">{curr_content}</{el}>'
            # reset
            curr_fg = ""
            curr_bg = ""
            curr_content = ""
        
        if fg is None:
            curr_content += " "
        else:
            curr_content += "\u2584"
        
        # update stuff
        j += 1
        if fg is not None:
            curr_fg = fg
        curr_bg = bg
    # output last content
    if curr_fg == "":
        html += f'<{el} class="B{color_id[curr_bg]}">{curr_content}</{el}>'
    else:
        html += f'<{el} class="B{color_id[curr_bg]} F{color_id[curr_fg]}">{curr_content}</{el}>'
    html += f"\n"
html += "</span></a>"

# Write to file
with open("out.html", 'w') as f:
    f.write(css + html)