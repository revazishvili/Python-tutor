import segno

link = "https://www.youtube.com/playlist?list=PLD1cetPscGlA"
segno.make_qr(link).save("qr.png", scale=12)
