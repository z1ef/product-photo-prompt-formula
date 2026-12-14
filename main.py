import os

ENTRY = """TEMPLATE: "studio e-commerce photo of [PRODUCT] in [COLOR] on seamless matte [BG_HEX] backdrop, 85mm lens f/8 ISO100, 45° hero angle, 5500K key light 45° left via 60x90cm softbox, white fill right, soft base shadow, clean edge reflection, 1:1 crop, centered, photorealistic, ultra-sharp. Negative: no hands/text/watermark/props/distortion. Swap only [PRODUCT]+[COLOR]."
EXAMPLE: "studio e-commerce photo of matte ceramic mug in sage green on seamless matte #F2F2F0 backdrop, 85mm lens f/8 ISO100, 45° hero angle, 5500K key light 45° left via 60x90cm softbox, white fill right, soft base shadow, clean edge reflection, 1:1 crop, centered, photorealistic, ultra-sharp. Negative: no hands/text/watermark/props/distortion.\""""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
