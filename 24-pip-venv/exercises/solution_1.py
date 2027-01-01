import segno

text = input("Text or link: ").strip()
segno.make_qr(text).save("color.png", scale=12, dark="darkblue", light="white")
print("Saved: color.png")
