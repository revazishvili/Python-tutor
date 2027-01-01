from segno import helpers

name = input("Wi-Fi name: ").strip()
password = input("Password: ").strip()

code = helpers.make_wifi(
    ssid=name, password=password, security="WPA"
)
code.save("wifi.png", scale=12, dark="darkblue")
print("Saved: wifi.png")
